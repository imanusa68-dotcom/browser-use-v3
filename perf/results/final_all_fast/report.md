# Bench report: final_all_fast (profile=baseline)

- Runs: 18, SR: 18/18 = 100.0% (Wilson CI [0.82, 1.00])
- T_task p50: 10.2s, mean: 10.3s
- N_steps mean: 3.0
- CDP cmds/run: 127.6, sleep ms/run: 30016.9
- fallback_rate: 0.00% (0 fallbacks / 72 actions)
- mis-click rate: 0.00% (0 mis-clicks / 18 clicks checked)

## Phase timings

| phase | n | p50 ms | p95 ms | total ms |
|---|---|---|---|---|
| agent.step | 36 | 3778.4 | 4766.0 | 135860.3 |
| browser.screenshot | 36 | 151.0 | 487.2 | 6878.2 |
| browser.state_request | 54 | 163.8 | 540.1 | 12591.8 |
| cdp.cmd | 2296 | 3.7 | 105.3 | 52641.4 |
| click.misclick_check | 18 | 757.6 | 831.3 | 13415.8 |
| dom.cdp_ax_tree | 54 | 12.3 | 361.0 | 4192.3 |
| dom.cdp_get_all_trees | 54 | 30.3 | 399.3 | 5576.2 |
| dom.get_dom_tree | 54 | 34.4 | 504.6 | 6563.4 |
| dom.get_serialized_dom_tree | 54 | 37.6 | 518.3 | 6738.7 |
| idle.sleep | 1320 | 21.1 | 2757.8 | 540303.9 |
| phase.execute_actions | 36 | 753.4 | 1179.9 | 17748.2 |
| phase.get_next_action | 36 | 2959.3 | 3301.2 | 106889.1 |
| phase.llm_call | 36 | 2958.9 | 3301.0 | 106874.8 |
| phase.multi_act | 54 | 272.8 | 1179.8 | 25749.2 |
| phase.prepare_context | 36 | 257.9 | 580.5 | 10970.0 |

## Per-run results

| task | run | ok | t(s) | steps | tokens_in | tokens_out | error |
|---|---|---|---|---|---|---|---|
| search_extract | 0 | Y | 10.39 | 3 | 12632 | 101 |  |
| search_extract | 1 | Y | 10.52 | 3 | 12632 | 101 |  |
| search_extract | 2 | Y | 10.23 | 3 | 12632 | 101 |  |
| form_fill | 0 | Y | 10.6 | 3 | 12647 | 158 |  |
| form_fill | 1 | Y | 10.69 | 3 | 12647 | 158 |  |
| form_fill | 2 | Y | 10.63 | 3 | 12647 | 158 |  |
| table_paginate | 0 | Y | 13.82 | 4 | 19549 | 119 |  |
| table_paginate | 1 | Y | 13.45 | 4 | 19549 | 119 |  |
| table_paginate | 2 | Y | 13.62 | 4 | 19549 | 119 |  |
| login_flow | 0 | Y | 9.81 | 3 | 12560 | 117 |  |
| login_flow | 1 | Y | 10.09 | 3 | 12560 | 117 |  |
| login_flow | 2 | Y | 10.17 | 3 | 12560 | 117 |  |
| modal_dismiss | 0 | Y | 9.89 | 3 | 12503 | 92 |  |
| modal_dismiss | 1 | Y | 10.07 | 3 | 12503 | 92 |  |
| modal_dismiss | 2 | Y | 10.1 | 3 | 12503 | 92 |  |
| heavy_dom | 0 | Y | 6.95 | 2 | 6854 | 52 |  |
| heavy_dom | 1 | Y | 7.56 | 2 | 6853 | 52 |  |
| heavy_dom | 2 | Y | 7.26 | 2 | 6854 | 52 |  |