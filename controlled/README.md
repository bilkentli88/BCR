# Beyond Demand Ranking | Controlled-study audit for IP&M

## What the data support

The public P4b archive contains 900 paired rows from 300 episodes. Subtracting fixed CGS from adaptive CGS and averaging gives +8.0912 percentage points. The archived interval is [7.7092, 8.4820]. An independent paired bootstrap gives [7.7009, 8.4884]. The archive supports the combined comparison against the original policies, which used evenly spaced units and separate spending caps.

The new post-hoc test asks whether varying the maintained count by episode helps given the same predictions, ranked list and pooled repair capacity. On the reconstructed test seeds, adaptive CGS is 83.48% versus 83.81% for the full fixed-count search. On 3,000 additional synthetic episodes it is 83.16% versus 83.45%. These differences are small. The result does not establish an advantage for a fixed policy on changing real workloads.

## Run

Use Python with numpy 2.3.5, pandas 2.2.3 and scikit-learn 1.8.0 (versions used here). Run from the extracted folder, supplying the original author ZIP separately.

    python analyze.py /path/to/budgeted-continual-retrieval-77EC.zip

No network or GPU required. The script reads CSV and JSON files directly and refits the Poisson model. It overwrites the generated CSVs beside the script. The archived study files are unchanged. Assertions verify 158 checksums, all training and validation counts, validation forecasts, the 720 validation maintenance counts and the archived mean. The largest validation forecast discrepancy was 4.3e-14.

## Reading the files

- replay uses 100 test episodes per regime starting at 610000, 620000 and 630000. Ties follow original unit order.
- ties uses the same seeds with NumPy quicksort to probe ties. Equal-score ordering can depend on software or CPU.
- extension uses 1,000 new episodes per regime starting at 810000, 820000 and 830000. The simulator, training and validation data are unchanged.
- episodes gives one row per episode and budget. CGS levels are proportions, differences ending in _pp are percentage points. The cells files average per regime and budget (low 0.35, medium 0.60, high 0.85). k is the adaptive count, averaged in the cell file. The two archive columns are original outcomes, not inputs to the new policy selection.
- summary gives paired contrasts in percentage points and percentile intervals over 10,000 stratified bootstrap draws of episodes. The same draw includes all three budgets. Training and validation are held fixed. These exploratory intervals omit model fitting and policy selection uncertainty and are not simultaneous intervals.

## Policies and decomposition

Each policy sees the same budget. In the following order, each step changes one aspect of the preceding policy. The decomposition is path-dependent.

1. even uses the historical validation winner's shares, separately floored, with evenly spaced units.
2. even_residual keeps the same units, using all leftover budget for repair (residual).
3. rank_locked keeps the same count but chooses the top predicted units (ranking).
4. rank_grid reselects the ranked count from the original distinct maintenance-share grid on the 80 validation episodes per regime and budget (grid_reselection).
5. rank_fixed selects among all feasible integer counts on the same validation cells (grid_expansion). Ties favor smaller counts.
6. adaptive optimizes the predicted objective for each episode (volume_vs_all_k). The alternative volume_vs_grid compares step 6 directly with step 4.

Steps 2–6 use the same residual rule. Steps 3–6 use the same ranking. The combined contrast is step 6 minus step 1. It is a new experiment. Its components must not be attributed numerically to the original 8.09-point estimate.

## Limits and next experiment

The ZIP does not provide the complete P4 simulation driver. Test counts are regenerated from the seed protocol, not read from original per-unit test rows. Arrival order and ranking tie resolution are not fully recoverable. Adaptive realized costs matched 663/900 archived rows under stable sorting and 820/900 under quicksort. All new policies use expected CGS over uniformly permuted arrivals. For U unmaintained instances each gets verification probability min(1, capacity/U), with per-unit P2b-R1 success indicators. This integrates order analytically under that assumption. No fresh model calls or real user logs are represented.

Within D1, D2 or D3 the total changed demand is constant. A fixed count tuned separately for each regime and budget has substantial information. Next, evaluate varying demand within regime using untouched seeds, identical observable features, and validation-only model and policy selection. Include a regime-calibrated fixed policy, a pooled fixed policy and an adaptive policy. Record each arrival order and tie rule, and report per-cell differences, even if negative. Keep the original held-out and prospective Wikimedia evidence separate.
