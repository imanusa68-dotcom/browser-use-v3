# Bench report: sanity_session3 (profile=baseline)

- Runs: 6, SR: 6/6 = 100.0% (Wilson CI [0.61, 1.00])
- T_task p50: 10.7s, mean: 10.6s
- N_steps mean: 3.0
- CDP cmds/run: 130.8, sleep ms/run: 31228.1

## Phase timings

| phase | n | p50 ms | p95 ms | total ms |
|---|---|---|---|---|
| agent.step | 12 | 3925.7 | 4962.9 | 47218.4 |
| browser.screenshot | 12 | 141.6 | 398.1 | 2269.4 |
| browser.state_request | 18 | 147.9 | 506.0 | 3786.8 |
| cdp.cmd | 785 | 3.1 | 111.8 | 13656.2 |
| dom.cdp_ax_tree | 18 | 11.6 | 344.6 | 1007.8 |
| dom.cdp_get_all_trees | 18 | 24.1 | 354.3 | 1262.4 |
| dom.get_dom_tree | 18 | 26.6 | 482.6 | 1563.6 |
| dom.get_serialized_dom_tree | 18 | 28.1 | 496.3 | 1617.8 |
| idle.sleep | 512 | 14.6 | 2005.9 | 187368.9 |
| phase.execute_actions | 12 | 874.0 | 1601.9 | 7805.1 |
| phase.get_next_action | 12 | 2960.3 | 3242.4 | 35615.3 |
| phase.llm_call | 12 | 2960.1 | 3242.1 | 35612.5 |
| phase.multi_act | 18 | 292.1 | 1601.8 | 10480.6 |
| phase.prepare_context | 12 | 259.6 | 480.0 | 3748.0 |

## Per-run results

| task | run | ok | t(s) | steps | tokens_in | tokens_out | error |
|---|---|---|---|---|---|---|---|
| search_extract | 0 | Y | 10.77 | 3 | 12632 | 101 |  |
| form_fill | 0 | Y | 11.93 | 3 | 12647 | 158 |  |
| table_paginate | 0 | Y | 14.12 | 4 | 19549 | 119 |  |
| login_flow | 0 | Y | 10.54 | 3 | 12560 | 117 |  |
| modal_dismiss | 0 | Y | 9.45 | 3 | 12494 | 92 |  |
| heavy_dom | 0 | Y | 7.06 | 2 | 6854 | 52 |  |