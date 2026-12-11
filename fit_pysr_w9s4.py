import os
import warnings
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_percentage_error
from pysr import PySRRegressor

warnings.filterwarnings("ignore")

df = pd.read_csv("tables/results_nmin8.csv").query("ok == True")
train, test = train_test_split(df, test_size=0.2, random_state=42)
ex_train, ex_test = df[df.AR <= 12], df[df.AR > 12]


def log_features(d):
    return pd.DataFrame(
        {
            "ln_AR": np.log(d["AR"].to_numpy()),
            "ln_TR": np.log(d["TR"].to_numpy()),
            "ln_tc": np.log(d["tc"].to_numpy()),
        }
    )


def fit_one(d_tr, target):
    model = PySRRegressor(
        maxsize=10,
        binary_operators=["+", "-", "*", "/"],
        unary_operators=[],
        niterations=50,
        populations=15,
        random_state=42,
        deterministic=True,
        parallelism="serial",
        verbosity=0,
        progress=False,
        temp_equation_file=True,
        delete_tempfiles=True,
    )
    model.fit(log_features(d_tr), np.log(d_tr[target].to_numpy()))
    return model


rows = []
for target in ("mass", "N_star", "f_min"):
    # Hold-out fit & eval
    m_ho = fit_one(train, target)
    pred_ho = np.exp(m_ho.predict(log_features(test)))
    r2_ho = r2_score(test[target], pred_ho)
    mape_ho = 100.0 * mean_absolute_percentage_error(test[target], pred_ho)
    best_row = m_ho.get_best()
    eq_ho = str(m_ho.sympy())
    comp_ho = int(best_row["complexity"])

    # Extrapolation fit & eval (AR <= 12 -> AR > 12)
    m_ex = fit_one(ex_train, target)
    pred_ex = np.exp(m_ex.predict(log_features(ex_test)))
    r2_ex = r2_score(ex_test[target], pred_ex)
    mape_ex = 100.0 * mean_absolute_percentage_error(ex_test[target], pred_ex)

    print(f"\n=== PySR ({target}, maxsize=10) ===")
    print(f"  log({target}) = {eq_ho}  [complexity={comp_ho}]")
    print(f"  Hold-out      : R2={r2_ho:6.3f}  MAPE={mape_ho:5.1f}%")
    print(f"  AR>12 extrap  : R2={r2_ex:6.3f}  MAPE={mape_ex:5.1f}%")

    rows.append(
        dict(
            target=target,
            complexity=comp_ho,
            log_equation=eq_ho,
            holdout_R2=round(float(r2_ho), 4),
            holdout_MAPE_pct=round(float(mape_ho), 2),
            extrap_R2=round(float(r2_ex), 4),
            extrap_MAPE_pct=round(float(mape_ex), 2),
        )
    )

os.makedirs("tables", exist_ok=True)
pd.DataFrame(rows).to_csv("tables/pysr_results_w9s4.csv", index=False)
