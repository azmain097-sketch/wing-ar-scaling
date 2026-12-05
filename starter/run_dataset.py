"""run_dataset.py - Latin Hypercube data generation with checkpointing.
Usage:  python run_dataset.py 250        (250 designs, 8-ply minimum gauge)
        python run_dataset.py 50 4       (50 designs at a 4-ply minimum gauge)"""
import sys
import numpy as np
import pandas as pd
from scipy.stats import qmc
from sizing import size_wing

n = int(sys.argv[1]) if len(sys.argv) > 1 else 250
n_min = int(sys.argv[2]) if len(sys.argv) > 2 else 8
KAPPA = 1.0        # <- replace with your frozen calibration multiplier (Week 6)

u = qmc.LatinHypercube(d=3, seed=42).random(n=n)
X = qmc.scale(u, l_bounds=[8, 0.3, 0.10], u_bounds=[14, 0.6, 0.14])
design = pd.DataFrame(X, columns=["AR", "TR", "tc"])

rows = []
for i, r in design.iterrows():
    try:
        out = size_wing(r.AR, r.TR, r.tc, n_min=n_min, kappa=KAPPA)
        rows.append({**r.to_dict(), "mass": out["mass"], "N_star": out["N_star"],
                     "f_min": out["f_min"], "converged": out["converged"],
                     "n_min": n_min, "ok": True, "err": ""})
    except Exception as e:                       # keep going, log the failure
        rows.append({**r.to_dict(), "ok": False, "err": str(e), "n_min": n_min})
    if i % 25 == 0:
        pd.DataFrame(rows).to_csv(f"tables/partial_nmin{n_min}.csv", index=False)
pd.DataFrame(rows).to_csv(f"tables/results_nmin{n_min}.csv", index=False)
print("done:", sum(r["ok"] for r in rows), "ok,", sum(not r["ok"] for r in rows), "failed")
