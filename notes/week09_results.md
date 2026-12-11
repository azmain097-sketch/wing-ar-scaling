# Week 9: Explicit Scaling Equations, Baselines, and Gate 2

## Session 1 – Power-Law Fits and Random Forest Baseline (`tables/results_nmin8.csv`, $N = 250$)
Scripts: `fit_equations.py` and `plot_trends_w9s1.py` (`figures/trends_linear_loglog.png`).
Model form: $\hat{y} = C \cdot AR^{a} \cdot TR^{b} \cdot (t/c)^{c}$ fitted on log-transformed training set (`n = 200`, `random_state = 42`).

| Target | Fitted equation ($n = 200$ train) | Power law hold-out ($R^2$, MAPE) | RF hold-out ($R^2$, MAPE) | Power law `AR > 12` ($R^2$, MAPE) | RF `AR > 12` ($R^2$, MAPE) |
| --- | --- | --- | --- | --- | --- |
| **`mass` [kg]** | $350.2 \cdot AR^{1.034}\, TR^{0.335}\, (t/c)^{-0.635}$ | `0.995`, `1.1%` | `0.962`, `3.1%` | `0.929`, `1.9%` | `-0.442`, `9.3%` |
| **`N_star`** | $326.8 \cdot AR^{-1.144}\, TR^{0.162}\, (t/c)^{0.414}$ | `0.582`, `11.2%` | `0.539`, `12.2%` | `-0.594`, `10.8%` | `-0.697`, `13.6%` |
| **`f_min`** | $7.507 \cdot AR^{-1.282}\, TR^{0.493}\, (t/c)^{0.919}$ | `0.625`, `13.6%` | `0.636`, `13.4%` | `-0.005`, `12.9%` | `-0.422`, `17.4%` |
