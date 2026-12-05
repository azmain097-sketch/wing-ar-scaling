# wing-ar-scaling (starter pack)

Reduced-order sizing of a CFRP transport wing box, for the thesis
"Aspect-Ratio Scaling Laws for Stringer Count and Minimum-Gauge Regimes in Composite Transport Wing Boxes".

## Run it
    python -m venv .venv            # then activate it
    pip install numpy scipy pandas matplotlib scikit-learn pytest
    python geometry.py              # prints 40.0 5.0 3.0
    python sizing.py                # first AR = 10 result
    python -m pytest -v             # 8 tests should pass

## Files
- `geometry.py`   wing and wing-box geometry (Week 2)
- `loads.py`      Schrenk lift, weight relief, shear and moment (Week 3)
- `materials.py`  IM7/8552 laminate stiffness and skin buckling constant (Week 4)
- `sizing.py`     cover/stringer/web/rib sizing and the stringer scan (Weeks 4-6)
- `run_dataset.py` Latin Hypercube runs with checkpoints (Week 8)
- `fit_equations.py` power laws, Random Forest, hold-out and extrapolation (Week 9)
- `mission.py`    drag polar, Breguet, MTOW closure, Monte Carlo skeleton (Week 10)
- `tests/test_all.py` starter tests

## Rules for using this pack (important)
1. It is a STARTER model. Read every function, add comments in your own words, and be able to explain it in your viva.
2. All masses, positions and stringer dimensions marked ASSUMPTION or placeholder must be justified or replaced.
3. Keep an AI-use log (what you asked, what you changed) and follow your college's AI policy.
