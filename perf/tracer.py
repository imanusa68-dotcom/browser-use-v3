"""
Lightweight JSONL span tracer for browser-use performance profiling.

Instruments hot-path functions via monkeypatching (zero code changes to
browser-use itself) and emits one JSON line per span:
  {"name", "t_start", "dur_ms", "task", "step", "attrs"}

Usage:
    from perf.tracer import Tracer, instrument
    tracer = Tracer("/path/to/spans.jsonl")
    instrument(tracer)
    ... run agent ...
    tracer.flush()
"""

import asyncio as _asyncio_mod
import functools
import json
import time
from contextlib import contextmanager
from pathlib import Path

# Pristine reference captured at import time, BEFORE instrument() monkeypatches
# asyncio.sleep — used internally by the mis-click grace wait so that bench
# instrumentation overhead is never counted as agent idle time.
_PRISTINE_SLEEP = _asyncio_mod.sleep


class Tracer:
	def __init__(self, out_path: str):
		self.out_path = Path(out_path)
		self.out_path.parent.mkdir(parents=True, exist_ok=True)
		self.spans: list[dict] = []
		self.task_id: str = ''
		self.current_step: int = 0
		self._t0 = time.monotonic()

	def emit(self, name: str, start: float, dur_ms: float, **attrs):
		self.spans.append(
			{
				'name': name,
				't_start': round(start - self._t0, 4),
				'dur_ms': round(dur_ms, 2),
				'task': self.task_id,
				'step': self.current_step,
				'attrs': attrs,
			}
		)

	@contextmanager
	def span(self, name: str, **attrs):
		s = time.monotonic()
		try:
			yield
		finally:
			self.emit(name, s, (time.monotonic() - s) * 1000, **attrs)

	def flush(self):
		with open(self.out_path, 'a') as f:
			for s in self.spans:
				f.write(json.dumps(s) + '\n')
		self.spans = []


# ---------------------------------------------------------------------------
# Iteration 3 additions: fallback_rate + mis-click detection.
# These patches are installed ONCE (idempotent) and route events to whichever
# tracer was passed to the most recent instrument() call, so repeated
# instrument() invocations across bench runs do not stack wrapper layers.
# ---------------------------------------------------------------------------
_CURRENT_TRACER: list = [None]  # mutable holder; [0] is the active Tracer
_EXTRAS_INSTALLED: list = [False]

# Canonicalization of `perf.fallback:` log messages into stable type keys.
_FALLBACK_TYPES = [
	('fast_input readback mismatch', 'input_readback_mismatch'),
	('fast_input failed', 'input_fast_path_error'),
	('between_actions_ceiling', 'between_actions_ceiling'),
	('between_actions probe error', 'between_actions_probe_error'),
	('network_idle_ceiling', 'network_idle_ceiling'),
	('network_idle poll error', 'network_idle_poll_error'),
	('rect not stable within ceiling', 'rect_stable_timeout'),
]


def _canonical_fallback_type(msg: str) -> str:
	for needle, key in _FALLBACK_TYPES:
		if needle in msg:
			return key
	return 'other'


class _PerfFallbackHandler:
	"""logging.Handler capturing `perf.fallback:` records into tracer spans.

	Implemented via composition (a real Handler subclass created lazily) to
	keep this module import-light.
	"""

	@staticmethod
	def install():
		import logging

		class H(logging.Handler):
			def emit(self, record):
				try:
					msg = record.getMessage()
				except Exception:
					return
				if 'perf.fallback:' not in msg:
					return
				tr = _CURRENT_TRACER[0]
				if tr is None:
					return
				now = time.monotonic()
				# store only the canonical type + a truncated, non-sensitive message head
				tr.emit('perf.fallback', now, 0.0, reason=_canonical_fallback_type(msg), msg=msg.split('perf.fallback:', 1)[1][:120])

		h = H(level=logging.DEBUG)
		logging.getLogger('browser_use').addHandler(h)
		_ensure_debug_reaches_handler()


def _ensure_debug_reaches_handler():
	"""Raise the browser_use logger (NOT its console handlers) to DEBUG so
	debug-level perf.fallback records reach our capture handler. Console
	handlers with an inherited (0) level are pinned to INFO so terminal output
	stays unchanged. Must be re-asserted after browser_use's setup_logging()
	runs (it resets the logger level on import / session start)."""
	import logging

	bu_logger = logging.getLogger('browser_use')
	if bu_logger.level == 0 or bu_logger.level > logging.DEBUG:
		for existing in bu_logger.handlers:
			# our capture handler was created with an explicit DEBUG level (10),
			# so only handlers inheriting the logger level (0) get pinned
			if existing.level == 0:
				existing.setLevel(logging.INFO)
		bu_logger.setLevel(logging.DEBUG)


_MISCLICK_SNAPSHOT_JS = (
	"(() => { const ae = document.activeElement;"
	" return location.href + '||' + (ae ? (ae.tagName + '#' + (ae.id||'') + '.' + (ae.getAttribute && (ae.getAttribute('name')||'') || '')) : '') +"
	" '||' + (document.documentElement ? document.documentElement.innerHTML.length : 0); })()"
)


async def _page_state_signature(watchdog) -> str | None:
	"""Cheap URL+focus+DOM-size signature of the current page; None on failure."""
	try:
		cdp_session = await watchdog.browser_session.get_or_create_cdp_session()
		res = await _asyncio_mod.wait_for(
			cdp_session.cdp_client.send.Runtime.evaluate(
				params={'expression': _MISCLICK_SNAPSHOT_JS, 'returnByValue': True},
				session_id=cdp_session.session_id,
			),
			timeout=1.0,
		)
		return str(res.get('result', {}).get('value'))
	except Exception:
		return None


def _install_misclick_detection():
	"""Wrap click handlers ONCE: snapshot page state before/after each click.

	Heuristic: a click after which URL, focused element AND DOM size are all
	unchanged (checked immediately, then polled every 50ms up to 250ms) is
	counted as a mis-click. Post-click snapshot failure (e.g. JS context
	destroyed by navigation) counts as 'changed' — navigation is not a
	mis-click. Detection uses the pristine (untraced) sleep so bench overhead
	never pollutes idle.sleep accounting.
	"""
	from browser_use.browser.watchdogs import default_action_watchdog as daw

	W = daw.DefaultActionWatchdog

	def make_wrapper(orig):
		@functools.wraps(orig)
		async def wrapper(self, event):
			tr = _CURRENT_TRACER[0]
			if tr is None:
				return await orig(self, event)
			before = await _page_state_signature(self)
			s = time.monotonic()
			result = await orig(self, event)
			# skip detection for clicks rejected by validation (no click happened)
			if isinstance(result, dict) and 'validation_error' in result:
				return result
			changed = None
			if before is not None:
				deadline = time.monotonic() + 0.25
				while True:
					after = await _page_state_signature(self)
					if after is None or after != before:
						changed = True
						break
					if time.monotonic() >= deadline:
						changed = False
						break
					await _PRISTINE_SLEEP(0.05)
			tr.emit(
				'click.misclick_check',
				s,
				(time.monotonic() - s) * 1000,
				misclick=(changed is False),
				known=(changed is not None),
			)
			return result

		return wrapper

	W.on_ClickElementEvent = make_wrapper(W.on_ClickElementEvent)
	W.on_ClickCoordinateEvent = make_wrapper(W.on_ClickCoordinateEvent)


def install_extras(tracer: Tracer):
	"""Install (once) the fallback-log capture + mis-click detection, and point
	them at the given tracer."""
	_CURRENT_TRACER[0] = tracer
	if not _EXTRAS_INSTALLED[0]:
		_EXTRAS_INSTALLED[0] = True
		_install_misclick_detection()  # imports browser_use (may run setup_logging) — do this BEFORE handler level fixup
		_PerfFallbackHandler.install()
	# setup_logging() may have reset the logger level since the last run — re-assert every time
	_ensure_debug_reaches_handler()


def _wrap_async(tracer: Tracer, name: str, fn, attr_fn=None):
	@functools.wraps(fn)
	async def wrapper(*args, **kwargs):
		s = time.monotonic()
		ok = True
		try:
			return await fn(*args, **kwargs)
		except Exception:
			ok = False
			raise
		finally:
			attrs = {'ok': ok}
			if attr_fn:
				try:
					attrs.update(attr_fn(args, kwargs))
				except Exception:
					pass
			tracer.emit(name, s, (time.monotonic() - s) * 1000, **attrs)

	return wrapper


def instrument(tracer: Tracer):
	"""Monkeypatch hot-path functions in browser-use 0.13.8 with tracing spans."""
	import asyncio as _asyncio

	# ---- Agent step phases ----
	from browser_use.agent import service as agent_service

	Agent = agent_service.Agent

	_orig_step = Agent.step

	async def traced_step(self, step_info=None):
		tracer.current_step = self.state.n_steps
		s = time.monotonic()
		try:
			return await _orig_step(self, step_info)
		finally:
			tracer.emit('agent.step', s, (time.monotonic() - s) * 1000)

	Agent.step = traced_step

	Agent._prepare_context = _wrap_async(tracer, 'phase.prepare_context', Agent._prepare_context)
	Agent._get_next_action = _wrap_async(tracer, 'phase.get_next_action', Agent._get_next_action)
	Agent._execute_actions = _wrap_async(tracer, 'phase.execute_actions', Agent._execute_actions)
	Agent.multi_act = _wrap_async(
		tracer, 'phase.multi_act', Agent.multi_act, lambda a, k: {'n_actions': len(a[1] if len(a) > 1 else k.get('actions', []))}
	)

	# LLM call (per-model)
	_orig_gmo = Agent.get_model_output

	async def traced_gmo(self, input_messages):
		s = time.monotonic()
		try:
			return await _orig_gmo(self, input_messages)
		finally:
			# approximate prompt char size
			try:
				chars = sum(len(str(m.content)) for m in input_messages)
			except Exception:
				chars = -1
			tracer.emit('phase.llm_call', s, (time.monotonic() - s) * 1000, prompt_chars=chars, n_msgs=len(input_messages))

	Agent.get_model_output = traced_gmo

	# ---- DOM extraction ----
	from browser_use.dom import service as dom_service

	DomService = dom_service.DomService
	DomService.get_serialized_dom_tree = _wrap_async(tracer, 'dom.get_serialized_dom_tree', DomService.get_serialized_dom_tree)
	DomService.get_dom_tree = _wrap_async(tracer, 'dom.get_dom_tree', DomService.get_dom_tree)
	DomService._get_all_trees = _wrap_async(tracer, 'dom.cdp_get_all_trees', DomService._get_all_trees)
	DomService._get_ax_tree_for_all_frames = _wrap_async(tracer, 'dom.cdp_ax_tree', DomService._get_ax_tree_for_all_frames)

	# ---- DOM watchdog: state request incl. screenshot ----
	from browser_use.browser.watchdogs import dom_watchdog as dw

	DOMWatchdog = dw.DOMWatchdog
	DOMWatchdog.on_BrowserStateRequestEvent = _wrap_async(
		tracer, 'browser.state_request', DOMWatchdog.on_BrowserStateRequestEvent
	)
	if hasattr(DOMWatchdog, '_capture_clean_screenshot'):
		DOMWatchdog._capture_clean_screenshot = _wrap_async(
			tracer, 'browser.screenshot', DOMWatchdog._capture_clean_screenshot
		)

	# ---- CDP command counting (send_raw on CDPClient) ----
	try:
		from cdp_use.client import CDPClient

		_orig_send_raw = CDPClient.send_raw

		@functools.wraps(_orig_send_raw)
		async def traced_send_raw(self, method, params=None, session_id=None):
			s = time.monotonic()
			try:
				return await _orig_send_raw(self, method, params=params, session_id=session_id)
			finally:
				tracer.emit('cdp.cmd', s, (time.monotonic() - s) * 1000, method=method)

		CDPClient.send_raw = traced_send_raw
	except Exception as e:
		print(f'CDP instrumentation failed: {e}')

	# ---- asyncio.sleep accounting (idle time) ----
	_orig_sleep = _asyncio.sleep

	async def traced_sleep(delay, result=None):
		if delay and delay > 0.001:
			s = time.monotonic()
			try:
				return await _orig_sleep(delay, result)
			finally:
				tracer.emit('idle.sleep', s, (time.monotonic() - s) * 1000, requested_s=delay)
		return await _orig_sleep(delay, result)

	_asyncio.sleep = traced_sleep

	# ---- Iteration 3: fallback_rate + mis-click detection ----
	install_extras(tracer)

	return tracer
