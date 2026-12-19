# Version 4 retrospective audit
From this directory use the package versions in requirements.txt.

    python audit.py
    python timing.py ../budgeted-continual-retrieval-77EC.zip

The first script reads the v3 panel results, panel.csv, answers.csv and the earlier Wikimedia replay queries.csv. It verifies cached passage identity, reports numeric scoring counts, computes the approximate fixed-policy cluster precision, and reproduces request-weighted contrasts. Its CSVs give discordant-entity contributions, raw numeric errors and pooled sensitivity results. The request-weighted bootstrap resamples workload indices within year and keeps budgets paired.

The second script refits the original Poisson model using full and completed-window development data. It uses the original costs, event draws and fixed family. It reproduces full-data forecast values and three point totals before reporting the new comparison. The input dates are UTC calendar days. The temporal check is limited to the earlier 58-event point evaluation. All files are for internal research use.
