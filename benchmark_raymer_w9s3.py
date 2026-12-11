import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_percentage_error
from fit_equations import fit_power_law, predict_power_law

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True")
train, test = train_test_split(df, test_size=0.2, random_state=42)
ex_train, ex_test = df[df.AR <= 12], df[df.AR > 12]


def raymer_basis(d):
    """Standard Raymer transport wing-weight geometric factors: AR^0.50 * (1+TR)^0.10 * (t/c)^-0.30."""
    return (d.AR ** 0.50) * ((1.0 + d.TR) ** 0.10) * (d.tc ** -0.30)


def eval_models(tr, te):
    rows = []

    # 1. Power law (3-parameter)
    coef = fit_power_law(tr, "mass")
    pred_pl = predict_power_law(coef, te)
    rows.append(("Power law (3-param)", f"C={np.exp(coef[0]):.1f}, a={coef[1]:.3f}", pred_pl))

    # 2. Random Forest baseline
    rf = RandomForestRegressor(n_estimators=300, random_state=42).fit(tr[["AR", "TR", "tc"]], tr["mass"])
    pred_rf = rf.predict(te[["AR", "TR", "tc"]])
    rows.append(("Random Forest (300 trees)", "non-parametric", pred_rf))

    # 3a. Raymer (constant-only recalibrated in log space for multiplicative fit)
    b_tr, b_te = raymer_basis(tr), raymer_basis(te)
    c_only = float(np.exp(np.mean(np.log(tr["mass"] / b_tr))))
    rows.append(("Raymer (constant only)", f"C={c_only:.1f}, a=0.500", c_only * b_te))

    # 3b. Raymer (constant + AR exponent recalibrated)
    fixed_tr = ((1.0 + tr.TR) ** 0.10) * (tr.tc ** -0.30)
    fixed_te = ((1.0 + te.TR) ** 0.10) * (te.tc ** -0.30)
    A = np.column_stack([np.ones(len(tr)), np.log(tr.AR)])
    beta, *_ = np.linalg.lstsq(A, np.log(tr["mass"] / fixed_tr), rcond=None)
    c_ar, a_ar = float(np.exp(beta[0])), float(beta[1])
    pred_r2 = c_ar * (te.AR ** a_ar) * fixed_te
    rows.append(("Raymer (C + AR exponent)", f"C={c_ar:.1f}, a={a_ar:.3f}", pred_r2))

    return [
        dict(
            method=m,
            params=p,
            R2=round(float(r2_score(te["mass"], yhat)), 4),
            MAPE_pct=round(float(100.0 * mean_absolute_percentage_error(te["mass"], yhat)), 2),
        )
        for m, p, yhat in rows
    ]


ho_df = pd.DataFrame(eval_models(train, test))
ho_df.insert(0, "split", "Hold-out (80/20)")

ex_df = pd.DataFrame(eval_models(ex_train, ex_test))
ex_df.insert(0, "split", "Extrap (AR > 12)")

out = pd.concat([ho_df, ex_df], ignore_index=True)
out.to_csv("tables/benchmark_mass_w9s3.csv", index=False)
print(out.to_string(index=False))
