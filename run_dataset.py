"""run_dataset.py - Latin Hypercube data generation with checkpointing.

Usage:
    python run_dataset.py 20         (20-design smoke test, 8-ply minimum gauge)
    python run_dataset.py 250        (250 designs, 8-ply minimum gauge)
    python run_dataset.py 50 4       (50 designs at 4-ply minimum gauge)
"""
import os
import sys
import pandas as pd
from scipy.stats import qmc
from sizing import size_wing

n = int(sys.argv[1]) if len(sys.argv) > 1 else 250
n_min = int(sys.argv[2]) if len(sys.argv) > 2 else 8

KAPPA = 2.6        # frozen Week 6 calibration multiplier (12.7 t / 4.924 t)
N_STATIONS = 100   # 100 spanwise stations for smooth f_min resolution (Week 6/7)
SEED = 42          # fixed LHS random seed for reproducibility

# Sample (AR, TR, t/c) uniformly via Latin Hypercube over the thesis design space
u = qmc.LatinHypercube(d=3, seed=SEED).random(n=n)
X = qmc.scale(u, l_bounds=[8.0, 0.3, 0.10], u_bounds=[14.0, 0.6, 0.14])
design = pd.DataFrame(X, columns=["AR", "TR", "tc"])

os.makedirs("tables", exist_ok=True)
rows = []
for i, r in design.iterrows():
    try:
        out = size_wing(
            r.AR, r.TR, r.tc,
            n_min=n_min, n_stations=N_STATIONS, kappa=KAPPA,
        )
        rows.append({
            **r.to_dict(),
            "mass": out["mass"],
            "N_star": out["N_star"],
            "f_min": out["f_min"],
            "converged": out["converged"],
            "n_min": n_min,
            "ok": True,
            "err": "",
        })
    except Exception as e:
        rows.append({**r.to_dict(), "ok": False, "err": str(e), "n_min": n_min})

    if i % 25 == 0:
        pd.DataFrame(rows).to_csv(f"tables/partial_nmin{n_min}.csv", index=False)

out_path = f"tables/results_nmin{n_min}.csv"
pd.DataFrame(rows).to_csv(out_path, index=False)
print(f"done ({out_path}):", sum(r["ok"] for r in rows), "ok,", sum(not r["ok"] for r in rows), "failed")
