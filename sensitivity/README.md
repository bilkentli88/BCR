# Reproduction of version 3 sensitivity tests

Run from this directory in a fresh environment with the packages in requirements.txt. No GPU or external data download is needed. The archived anonymous repository is an unchanged input. The panel, neural answers, arrivals and episode reference values come from the historical panel pilot. Only its cached predictions are replayed. The original Wikimedia grid is supplied for verification. The code writes new copies of the result tables in this folder.

    python controlled.py ../budgeted-continual-retrieval-77EC.zip
    python wikimedia.py ../budgeted-continual-retrieval-77EC.zip
    python panel_test.py
    python verify.py

Start with paired.csv (CGS percent, contrasts in percentage points, 5,000 paired draws within year), schedule_grid.csv (decoded interval codes), panel_results.csv (CGS fractions), wiki_results.csv (counts) and the three summary CSVs (controlled, adaptive minus comparator in percentage points, 10,000 paired draws within regime). The final row in each summary is the matched comparison. The original controlled row is a reconstruction integrating over uniform arrival permutations. The original archive statistic is printed separately. In strict and equal settings validation selects a new comparator. Stable units are unchanged. In Wikimedia, equal means the same event or query-level bit for repair as maintenance. Earlier and later have different outcome sources.

Panel results use zero stale credit and equal current actions throughout. Net and action or success changes are relative to point. Predicted and changed_k repeat the MC versus point diagnostic across every policy row, so filter policy to mc before counting. Predicted is a modeled reduction in overflow. Positive net means additional realized correct answers. Overflow counts requests left stale. The greedy rule stops at the first non-improving point increment. Single uses only batch size one. Periodic uses the full schedule grid. Some grid codes describe equivalent rules. Ties use the first listed schedule. The clock counts requests, not elapsed time. Lazy service uses an update on the triggering query. These simulations do not profile real latency.

All comparisons are retrospective. Workload resampling holds the three test years and reader fixed. Repeated budgets and questions are not independent samples. Results are for author review. Check data and model redistribution permissions before public release.
