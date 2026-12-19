# Repair uncertainty in budgeted continual retrieval

## Result

On 3,000 fresh synthetic episodes, the Monte Carlo correction improved expected current grounded success (CGS) relative to the deterministic planner under all six conditions. With a perfectly predictive binary cue (E2), the planned contrast is +0.100 pp [0.079, 0.121]. Relative to the validation lookup with the same binary cue the result is −0.199 pp [−0.243, −0.156]. None of the three stochastic policies beat this lookup on average in any condition. This comparison concerns fixed trained policies, not all possible adaptive rules.

## Reproduction

Use Python with numpy 2.3.5, pandas 2.2.3, scipy 1.17.0 and scikit-learn 1.8.0. Run from the extracted folder.

    python run.py /path/to/budgeted-continual-retrieval-77EC.zip
    python verify.py

The original author ZIP is separate. Verify.py can check the packaged results without it. The run replaces the generated CSVs. See base.md for the earlier design and protocol.md for overrides. Local checksums in freeze.txt use the original directory layout. The experiment used CPU simulation only. No model inference or production logs were added.

## Reading the data

results.csv contains differences in percentage points (first minus second) and marginal 95% paired intervals. means.csv and cells.csv give CGS proportions by condition and by regime/budget. episodes.csv.gz contains the 54,000 paired rows. Original denotes the P4 point planner, calibrated uses the binary signal for total demand. Fixed optimizes one count per regime and budget, signal one per regime, budget and binary cue, and pooled one per budget. All use identical ranked prefixes. Oracle sees realized counts and outcomes. The nb, poisson and mc columns use respectively negative binomial, Poisson and empirical scenario coverage. Suffix _k gives maintained count, _switch indicates a different count from calibrated. At the calibrated count, _bias and _abs give signed and absolute errors in predicted repair usage, in queries. det denotes the calibrated deterministic forecast.

## Mathematical note for the revision

Condition on pre-horizon information and fix a ranked prefix k. Let U be its remaining query count, mu its conditional mean, and n its integer repair capacity. Under homogeneous success rates the deterministic objective exceeds the correct conditional objective by

    (pV - pS) G(k), where G(k) = min(mu,n) - E[min(U,n)].

If mu <= n, then G = E[(U-n)+]. Otherwise G = E[(n-U)+]. Both identities follow by subtracting the capped count from U or n respectively. G is positive exactly when both sides of the threshold have positive probability. For integer counts, E[min(U,n)] is the sum from j=1 through n of Pr(U>=j), used independently in verify.py.

For deterministic maximizer d and stochastic maximizer s on the same finite set of prefixes, subtract their objectives to obtain

    0 <= J(s)-J(d) <= (pV-pS)[G(d)-G(s)] <= (pV-pS) G(d).

Here J is the true stochastic expected success count. Divide by 240 for CGS. This bound requires correct conditional means, a correct distribution for J and homogeneous success rates with pV >= pS. It is not an empirical guarantee for fitted forecasts or heterogeneous unit flags. A large gap need not change the optimizer if competing prefixes have similar gaps. This argument makes no claim about optimality over unrestricted subsets.

## Limitations

The test generator imposes a binary signal and two demand levels per regime in E2. A two-count lookup is well matched to this setting. E5 and E6 change the future relation without retraining. Monte Carlo uses continuous mean-normalized residual scenarios and the parametric models do not enforce the finite query horizon. Coverage errors can reflect mean misspecification as well as uncertainty. Trials reuse the earlier development split. Intervals condition on it and do not correct for multiple comparisons. Results are synthetic and should be reported separately from the original controlled study and Wikimedia traces.
