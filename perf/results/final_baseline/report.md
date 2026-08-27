# Bench report: final_baseline (profile=baseline)

- Runs: 18, SR: 18/18 = 100.0% (Wilson CI [0.82, 1.00])
- T_task p50: 10.6s, mean: 10.6s
- N_steps mean: 3.0
- CDP cmds/run: 135.1, sleep ms/run: 31202.2
- fallback_rate: 0.00% (0 fallbacks / 72 actions)
- mis-click rate: 0.00% (0 mis-clicks / 18 clicks checked)

## Phase timings

| phase | n | p50 ms | p95 ms | total ms |
|---|---|---|---|---|
| agent.step | 36 | 3919.7 | 5428.5 | 141659.2 |
| browser.screenshot | 36 | 155.3 | 436.6 | 7039.9 |
| browser.state_request | 54 | 167.9 | 592.4 | 12821.5 |
| cdp.cmd | 2431 | 3.1 | 102.7 | 56343.0 |
| click.misclick_check | 18 | 860.4 | 962.4 | 15273.3 |
| dom.cdp_ax_tree | 54 | 18.1 | 414.5 | 3979.1 |
| dom.cdp_get_all_trees | 54 | 33.2 | 420.5 | 5135.5 |
| dom.get_dom_tree | 54 | 34.4 | 547.6 | 6062.3 |
| dom.get_serialized_dom_tree | 54 | 36.5 | 565.5 | 6234.5 |
| idle.sleep | 1523 | 16.0 | 2052.2 | 561639.9 |
| phase.execute_actions | 36 | 868.3 | 1915.0 | 22978.9 |
| phase.get_next_action | 36 | 2959.7 | 3301.6 | 106896.6 |
| phase.llm_call | 36 | 2959.3 | 3301.3 | 106882.2 |
| phase.multi_act | 54 | 263.3 | 1679.5 | 30725.2 |
| phase.prepare_context | 36 | 260.2 | 564.2 | 11536.8 |

## Per-run results

| task | run | ok | t(s) | steps | tokens_in | tokens_out | error |
|---|---|---|---|---|---|---|---|
| search_extract | 0 | Y | 10.84 | 3 | 12632 | 101 |  |
| search_extract | 1 | Y | 10.17 | 3 | 12632 | 101 |  |
| search_extract | 2 | Y | 10.36 | 3 | 12632 | 101 |  |
| form_fill | 0 | Y | 11.49 | 3 | 12647 | 158 |  |
| form_fill | 1 | Y | 12.0 | 3 | 12647 | 158 |  |
| form_fill | 2 | Y | 11.9 | 3 | 12647 | 158 |  |
| table_paginate | 0 | Y | 14.06 | 4 | 19549 | 119 |  |
| table_paginate | 1 | Y | 14.14 | 4 | 19549 | 119 |  |
| table_paginate | 2 | Y | 13.65 | 4 | 19549 | 119 |  |
| login_flow | 0 | Y | 10.98 | 3 | 12560 | 117 |  |
| login_flow | 1 | Y | 10.86 | 3 | 12560 | 117 |  |
| login_flow | 2 | Y | 10.44 | 3 | 12560 | 117 |  |
| modal_dismiss | 0 | Y | 9.6 | 3 | 12503 | 92 |  |
| modal_dismiss | 1 | Y | 9.56 | 3 | 12503 | 92 |  |
| modal_dismiss | 2 | Y | 10.03 | 3 | 12503 | 92 |  |
| heavy_dom | 0 | Y | 7.09 | 2 | 6854 | 52 |  |
| heavy_dom | 1 | Y | 7.11 | 2 | 6854 | 52 |  |
| heavy_dom | 2 | Y | 6.92 | 2 | 6853 | 52 |  |