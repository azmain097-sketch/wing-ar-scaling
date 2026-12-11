"""fit_equations.py - Tier-1 power laws, Random Forest baseline, hold-out and extrapolation tests.

Usage: python fit_equations.py tables/results_nmin8.csv
"""
import sys
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error


def fit_power_law(d, target):
    """Fit log(y) = ln C + a*log(AR) + b*log(TR) + c*log(tc) by ordinary least squares."""
    A = np.column_stack([np.ones(len(d)), np.log(d.AR), np.log(d.TR), np.log(d.tc)])
    coef, *_ = np.linalg.lstsq(A, np.log(d[target]), rcond=None)
    return coef  # [ln C, a, b, c]


def predict_power_law(coef, d):
    """Evaluate y = exp(ln C) * AR^a * TR^b * (t/c)^c on DataFrame d."""
    return np.exp(coef[0]) * d.AR**coef[1] * d.TR**coef[2] * d.tc**coef[3]


def report(name, y_true, y_pred):
    """Print R2 and MAPE [%] for one model and split."""
    r2 = r2_score(y_true, y_pred)
    mape = 100.0 * mean_absolute_percentage_error(y_true, y_pred)
    print(f"{name:34s} R2={r2:6.3f}  MAPE={mape:5.1f}%")
    return r2, mape


if __name__ == "__main__":
    df = pd.read_csv(sys.argv[1]).query("ok == True")
    train, test = train_test_split(df, test_size=0.2, random_state=42)
    ex_train, ex_test = df[df.AR <= 12], df[df.AR > 12]

    for target in ["mass", "N_star", "f_min"]:
        d_tr, d_te = train[train[target] > 0], test[test[target] > 0]
        coef = fit_power_law(d_tr, target)
        C = np.exp(coef[0])
        print(f"\n== {target}: C={C:.4g}, exponents (AR, TR, t/c) = {np.round(coef[1:], 3)}")
        report("power law, hold-out", d_te[target], predict_power_law(coef, d_te))
        rf = RandomForestRegressor(n_estimators=300, random_state=42).fit(d_tr[["AR", "TR", "tc"]], d_tr[target])
        report("random forest, hold-out", d_te[target], rf.predict(d_te[["AR", "TR", "tc"]]))

        e_tr, e_te = ex_train[ex_train[target] > 0], ex_test[ex_test[target] > 0]
        if len(e_te) > 3:
            coef2 = fit_power_law(e_tr, target)
            report("power law, AR>12 extrapolation", e_te[target], predict_power_law(coef2, e_te))
            rf2 = RandomForestRegressor(n_estimators=300, random_state=42).fit(e_tr[["AR", "TR", "tc"]], e_tr[target])
            report("random forest, AR>12 extrapolation", e_te[target], rf2.predict(e_te[["AR", "TR", "tc"]]))
