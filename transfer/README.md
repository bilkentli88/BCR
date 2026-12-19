# IP&M | Transfer to new operating conditions

Read protocol.md for the frozen design. Local hashes in freeze.txt document the script, design and source ZIP in the original folder structure. This is a synthetic follow-up, with no new LLM or user-log evaluations. The continuous signal controls a binomial count. All operating ranges are experimental choices. Prices vary across episodes, with one cost per action type within each episode.

## Main results

Joint extrapolation improved Monte Carlo CGS relative to ExtraTrees by 0.329 percentage points (95% interval 0.252 to 0.407) and relative to price-aware replay by 0.069 (0.009 to 0.129). The second contrast is about 0.17 additional successful answers per 240-query episode. At low maintenance-to-repair cost ratios the difference vs replay was +0.157 points and at high ratios it was −0.020. Within development ranges replay won by 0.254 points. Reversing the signal resulted in a 1.180-point loss vs replay and a 2.0-point loss vs the original controller that ignores the cue. The estimates are conditional on fixed development data and generator assumptions. No general superiority is established.

## Reproduction

Use Python with NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and scikit-learn 1.8.0. The source author ZIP is separate. From this directory run

    python run.py /path/to/budgeted-continual-retrieval-77EC.zip
    python check.py

The first script fits the original P4 unit ranker and simulates new workloads. It replaces the main CSV outputs. The second can check the packaged data independently, recompute all 216 point contrasts, verify feasibility and paired decisions, and write direction.csv. Its additional exploratory intervals resample episodes within each direction without regime stratification.

## Columns

results.csv reports first policy minus second in percentage points and marginal 95% bootstrap limits. means.csv, cells.csv, ratio.csv and episodes.csv.gz give levels on a 0–1 scale. The 18,000 rows share 3,000 test seeds across six settings. Suffix _k denotes selected count and _switch disagreement with calibrated count. M and V are maintenance and extra repair costs, r their ratio, b the budget fraction, x the observed cue. Changed is realized demand. Forecast is predicted total.

mc uses 512 resampled residual-demand ratios normalized by their mean for each prefix. nb uses negative binomial variance mu + alpha*mu^2 with nonnegative calibration residual moment estimate per prefix. poisson sets dispersion to zero. All three share the calibrated point planner's means. Their coverage is expected min(demand,repair capacity). Poisson and NB can exceed the finite horizon and MC uses continuous approximations. Original ignores the cue for volume. Replay reprices archived development episodes under current costs, with the same prefix count applied to each episode's own ranked list. It searches every feasible count as do the planners. ExtraTrees, fixed and lookup have a coarser 21-fraction action grid, so planner vs trees alone does not isolate the value of stochastic planning. Oracle sees future outcomes and is a diagnostic only.
