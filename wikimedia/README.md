# Retrospective Wikimedia evaluation for IP&M

## Interpretation

The three stochastic planners reproduced the point planner's success totals in every budget cell. Only five of 158 counts changed for Monte Carlo. All five focal decisions matched. This is evidence of policy similarity under the archived conditions. It does not establish equivalence in other settings. The two samples are distinct, and each budget grid repeatedly evaluates a single workload. Do not pool the 158 cells as independent observations.

P5 uses deterministic hash draws at frozen primitive success rates. The implemented hash follows the original notebook's salt-first order. All 15 fixed CGS values and the three adaptive counts reproduce. P7 uses archived event-level maintenance and verification bits propagated across template repetitions, with zero success after repair exhaustion. All 79 original P7 counts and all 376 paired outcomes at 0.88 match. These are pageview-derived workloads. There are no new model calls, human judgments or logged user queries.

The P7 gain over maximal maintenance is four net successes (seven wins and three losses). A new 5,000-draw fixed-allocation QID bootstrap gives [-0.535, 2.961] pp before rounding. Preserve the paper's original 2,000-draw interval for the original endpoint. The bootstrap does not refit the model, rerun allocation, or generalize over independent time windows.

## Reproduce

Use Python with NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0 and scikit-learn 1.8.0. Run from this directory. The anonymous ZIP is separate.

    python run.py /path/to/budgeted-continual-retrieval-77EC.zip
    python check.py /path/to/budgeted-continual-retrieval-77EC.zip

The first command replaces the main CSVs and checks original anchors. The second reruns with clipped means preserving rank in bounded/ and checks the original grid. freeze.txt covers the primary analysis and source ZIP in the original directory layout. The clipping test was added after inspection.

## Files and assumptions

focal.csv and grid.csv give CGS proportions. k counts maintained events. capacity and used refer to query repairs. point uses frozen forecast means, max spends the maximum feasible amount on maintenance. f0 to f75 reserve fixed shares for maintenance with leftover budget transferred to repair. demand_oracle uses actual counts within the frozen ranking; outcome_oracle uses actual success bits too. Neither is deployable. contrasts.csv reports percentage points and conditional intervals. queries.csv contains paired binary outcomes. forecast.csv uses query-count units. In bounded/ the forecast.csv file still describes raw inputs, with clipping applied after input diagnostics.

The three uncertainty models adapt the synthetic procedures to single event batches. NB2's development dispersion estimate hit zero, so it reverts to Poisson. Monte Carlo rescales sampled multiplicities to preserve event means and can exceed the ordinal range. Replay resamples whole development batches at the test price and optimizes the expected payoff using archived planning probabilities. It differs from the continuous synthetic nearest-neighbor policy. Calibration assumes independent draws despite potential entity clustering. The price and reliability profile is fixed. These limitations constrain all comparisons.

## Suggested manuscript language

In a retrospective reanalysis of the two Wikimedia workloads, uncertainty-aware repair planning selected the same maintenance counts as the deterministic planner at all five focal operating points. Across the exploratory budget grid, Monte Carlo planning changed the selected count at two of 79 budgets in the temporal sample and three of 79 in the entity-disjoint sample. These changes left aggregate CGS unchanged. At the entity-disjoint mixed budget, both planners and the development replay comparator selected 92 events and achieved 368 successes in 376 instances. The observed advantage over maximal maintenance therefore cannot be attributed to uncertainty modeling.
