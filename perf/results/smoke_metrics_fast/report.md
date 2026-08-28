# Bench report: smoke_metrics_fast (profile=baseline)

- Runs: 1, SR: 1/1 = 100.0% (Wilson CI [0.21, 1.00])
- T_task p50: 10.5s, mean: 10.5s
- N_steps mean: 3.0
- CDP cmds/run: 133, sleep ms/run: 29943.6
- fallback_rate: 0.00% (0 fallbacks / 4 actions)
- mis-click rate: 0.00% (0 mis-clicks / 1 clicks checked)

## Phase timings

| phase | n | p50 ms | p95 ms | total ms |
|---|---|---|---|---|
| agent.step | 2 | 3237.1 | 4372.4 | 7609.5 |
| browser.screenshot | 2 | 109.7 | 188.3 | 298.0 |
| browser.state_request | 3 | 119.7 | 198.8 | 347.9 |
| cdp.cmd | 133 | 3.4 | 63.4 | 2296.5 |
| click.misclick_check | 1 | 693.0 | 693.0 | 693.0 |
| dom.cdp_ax_tree | 3 | 8.3 | 21.9 | 36.8 |
| dom.cdp_get_all_trees | 3 | 23.2 | 40.9 | 76.8 |
| dom.get_dom_tree | 3 | 24.6 | 46.2 | 84.4 |
| dom.get_serialized_dom_tree | 3 | 25.3 | 48.2 | 87.6 |
| idle.sleep | 74 | 30.1 | 2188.5 | 29943.6 |
| phase.execute_actions | 2 | 0.7 | 977.5 | 978.2 |
| phase.get_next_action | 2 | 2859.6 | 2968.0 | 5827.7 |
| phase.llm_call | 2 | 2859.3 | 2967.7 | 5827.1 |
| phase.multi_act | 3 | 308.6 | 977.4 | 1286.7 |
| phase.prepare_context | 2 | 264.1 | 531.1 | 795.2 |

## Per-run results

| task | run | ok | t(s) | steps | tokens_in | tokens_out | error |
|---|---|---|---|---|---|---|---|
| search_extract | 0 | Y | 10.48 | 3 | 12632 | 101 |  |