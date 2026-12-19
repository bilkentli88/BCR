# Beyond Demand Ranking
## Replication guide for the IP&M revision

Use a fresh extraction before rerunning scripts. The scripts write result files to their working directories. The original input archive is budgeted-continual-retrieval-77EC.zip. Keep it compressed. It contains the original benchmarks, notebooks, locks and audit archives. Nested README files describe earlier versions of each experiment. The root instructions here use the current layout.

### Check the packaged results

Use a fresh Python 3.12 environment on a machine with a POSIX shell and sha256sum. Install dependencies with python -m pip install -r requirements.txt. Then run sh verify.sh from the root. The script checks file hashes before writing any results. Rerun it on a clean copy if the outputs have changed. It tests the theory examples, matched comparisons, field-level audit, timing and weighting analyses, and stochastic and transfer summaries. It replays the CPU and neural arms from cached outputs. It does not acquire new pageviews, run GPU inference, or reproduce the original hardware timings. Review scripts before execution, including the archived pilot code loaded by panel_audit/audit.py.

### Locate the evidence

| Manuscript | Inputs and results |
|---|---|
| Section 3 | check_theory.py contains finite-support numerical checks. The proofs are in the manuscript. |
| Tables 1 and 2 | Original archive results/mechanism and the P4a development archive. controlled/replay_cells.csv, replay_summary.csv and extension_summary.csv give reconstructed comparisons. sensitivity contains the strict and equal variants. |
| Table 3 | variable/results.csv, stochastic/results.csv and transfer/results.csv. See protocol.md in each directory. The signed contrast uses the first policy minus the second. |
| Tables 4 to 6 | Original archive data/p5_benchmark, results/p5_confirmatory and P5 action-cost audit archives. wikimedia/focal.csv and grid.csv give replays. |
| Figure 1 | Original PDF supplied separately here. The original archive contains the P7 pre-outcome grid and prospective outcome files. |
| Table 7 and precision | fields/records.csv and results.txt. precision/clusters.csv, audit.log and timing.csv cover the separate precision and label-window checks. |
| Tables 8 and 9 | sensitivity/panel_results.csv and paired.csv. Filter the MC policy before counting changes. The main price ratio is 2.8175294672733813. schedule_grid.csv describes all schedules. |
| Table 10 | precision/weighted.csv. Resampling keeps all three budgets of a workload together. |

### Regenerate individual analyses

Inside controlled run python analyze.py ../budgeted-continual-retrieval-77EC.zip. Inside each of variable, stochastic, transfer and wikimedia run python run.py ../budgeted-continual-retrieval-77EC.zip. Run python check.py ../budgeted-continual-retrieval-77EC.zip inside wikimedia for the bounded sensitivity. See sensitivity/README.md for the four sensitivity commands. In fields run python audit.py ../budgeted-continual-retrieval-77EC.zip. Both precision scripts and the cached verification steps are included in verify.sh. Some scripts use archived snapshots of preceding outputs, so changing an upstream study requires updating dependent inputs explicitly. For a new model run see IPM_temporal_pilot.ipynb. The supplied pilot_outputs.zip contains the run used in the article.

### Provenance and limitations

Wikidata records and Turkish Wikipedia pageviews are source observations. Arrival order and repeated questions are constructed. The panel uses historical Gapminder data via Plotly, https://www.gapminder.org/data/ and https://cran.r-project.org/package=gapminder . Changes include field selection, formatting and synthetic question and request generation. Model identifiers and environment details are in pilot_outputs.zip. No weights or independent human ratings are supplied. The automated field audit compares stored strings. It does not assess human semantic agreement. Source-specific permissions and attribution requirements remain applicable. No blanket redistribution license is granted here.
