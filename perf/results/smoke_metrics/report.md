# Bench report: smoke_metrics (profile=baseline)

- Runs: 1, SR: 1/1 = 100.0% (Wilson CI [0.21, 1.00])
- T_task p50: 10.8s, mean: 10.8s
- N_steps mean: 3.0
- CDP cmds/run: 130, sleep ms/run: 31460.3
- fallback_rate: 0.00% (0 fallbacks / 4 actions)
- mis-click rate: 0.00% (0 mis-clicks / 1 clicks checked)

## Phase timings

| phase | n | p50 ms | p95 ms | total ms |
|---|---|---|---|---|
| agent.step | 2 | 3210.6 | 4311.8 | 7522.4 |
| browser.screenshot | 2 | 105.6 | 152.8 | 258.4 |
| browser.state_request | 3 | 112.2 | 162.4 | 298.1 |
| cdp.cmd | 130 | 2.8 | 110.7 | 2105.2 |
| click.misclick_check | 1 | 828.2 | 828.2 | 828.2 |
| dom.cdp_ax_tree | 3 | 9.3 | 19.8 | 35.9 |
| dom.cdp_get_all_trees | 3 | 16.8 | 38.1 | 69.9 |
| dom.get_dom_tree | 3 | 18.9 | 43.7 | 78.5 |
| dom.get_serialized_dom_tree | 3 | 19.8 | 45.9 | 82.0 |
| idle.sleep | 91 | 50.3 | 2435.4 | 31460.3 |
| phase.execute_actions | 2 | 0.6 | 1255.1 | 1255.7 |
| phase.get_next_action | 2 | 2860.6 | 2968.3 | 5828.9 |
| phase.llm_call | 2 | 2860.2 | 2968.0 | 5828.2 |
| phase.multi_act | 3 | 506.1 | 1255.1 | 1761.7 |
| phase.prepare_context | 2 | 192.0 | 237.8 | 429.7 |

## Per-run results

| task | run | ok | t(s) | steps | tokens_in | tokens_out | error |
|---|---|---|---|---|---|---|---|
| search_extract | 0 | Y | 10.79 | 3 | 12632 | 101 |  |