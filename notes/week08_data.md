# Week 8: Data Quality Control, Splits, and Dictionary

## Session 3 – Quality Control Report
Script: `qc_dataset_w8s3.py`; figures: `figures/qc_histograms.png` (`119 KB`) and `figures/qc_pairplot.png` (`651 KB`).

| Dataset | Rows | `ok == True` | `converged == True` | Numeric NaNs | Duplicate `(AR, TR, tc)` |
| --- | --- | --- | --- | --- | --- |
| `tables/results_nmin8.csv` | `250` | `250` (`100%`) | `250` (`100%`) | `0` | `0` |
| `tables/results_nmin4.csv` | `50` | `50` (`100%`) | `50` (`100%`) | `0` | `0` |
| `tables/results_nmin12.csv` | `50` | `50` (`100%`) | `50` (`100%`) | `0` | `0` |

### Distributions & Extreme/Outlier Investigation (`n_min = 8`, `N = 250`)
- **`AR`, `TR`, `t/c` histograms:** Uniformly distributed across `[8, 14]`, `[0.3, 0.6]`, and `[0.10, 0.14]` as expected from Latin Hypercube sampling.
- **`mass`:** **`0` IQR outliers** (IQR fences `5.40–19.12 t`; observed range `7.31–17.16 t`). Lightest design is short/tapered/thick (`AR=8.32, TR=0.306, tc=0.130 → 7.31 t`); heaviest is slender/full-chord/thin (`AR=13.45, TR=0.527, tc=0.106 → 17.16 t`).
- **`N_star` (`9` high-tail points `14–17` vs `Q1=6, Q3=9`):** Every high-`N*` point occurs at low aspect ratio (`AR = 8.07–9.36`, plus `AR=10.34, TR=0.594`). As shown in the Week 5 stringer scan, the discrete ply/zone optimum is multi-modal, and at low `AR` the secondary minimum around `14–17` stringers becomes slightly lighter.
- **`f_min` (`10` high-tail points `6.13–8.93%` vs `Q1=2.61%, Q3=4.02%`):** Nine of these ten points are the exact same low-`AR` high-`N*` designs (plus `AR=9.28, N*=12` and `AR=9.07, N*=13`), where narrower skin pitch $p = w/(N+1)$ and lower bending loads push more outboard stations to the `8`-ply minimum gauge.
- **Decision:** Keep all `250` rows—all outliers are physically meaningful and converged (`100%`), not numerical failures.

---

## Session 4 – Train/Test & Extrapolation Split Definitions
Script: `make_splits_w8s4.py`; saved to `tables/splits_nmin8.csv` (matching `fit_equations.py` logic on `tables/results_nmin8.csv`).

| Split | Rule | Train count & range | Test count & range |
| --- | --- | --- | --- |
| **`holdout_split`** | `train_test_split(test_size=0.2, random_state=42)` | `200` (`80.0%`): `AR [8.02, 13.96]`, `TR [0.30, 0.60]`, `t/c [0.100, 0.140]` | `50` (`20.0%`): `AR [8.03, 14.00]`, `TR [0.31, 0.59]`, `t/c [0.100, 0.140]` |
| **`extrap_split`** | `AR <= 12` (train) vs `AR > 12` (test) | `166` (`66.4%`): `AR [8.02, 11.98]`, `TR [0.30, 0.60]`, `t/c [0.100, 0.140]` | `84` (`33.6%`): `AR [12.00, 14.00]`, `TR [0.31, 0.59]`, `t/c [0.101, 0.140]` |
