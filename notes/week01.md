# Week 1 Notes

## Day 1 – Setup
- Verified Python 3.13.17, Git 2.56.1 (`Azmain <azmain097@gmail.com>`), and VS Code 1.148.0 with Microsoft Python and Jupyter extensions installed.
- PowerShell execution policy (`CurrentUser`) is already `RemoteSigned`.
- Created project folder `wing-ar-scaling` and virtual environment `.venv`.
- Installed `numpy`, `scipy`, `pandas`, `matplotlib`, `scikit-learn`, and `pytest`.
- Added `.gitignore`, `hello_wing.py`, and initialized local Git repo on `main`.

## Week 1 Review & Day 7
- **What I did:**
  - Set up VS Code, Python 3.13.17, `.venv`, required packages, and GitHub repository.
  - Built and ran `hello_wing.py`, `basics.py`, `loops.py`, `functions.py`, and `plot_chord.py` (producing `figures/chord.png`).
  - Started `notes/hours.md`, `notes/ai_starter_log.md`, and `notes/base_paper_numbers.md` (Ziakos & Cini, 2026).
  - Re-ran all Week 1 scripts cleanly on Day 7, extracted `wing-ar-scaling-starter.zip` into `starter/`, and ran `starter/sizing.py` (`mass = 4923.9 kg`, `N_star = 8`, `f_min = 0.0292`, `converged = True`, `0.01 s`).
- **What was hard:**
  - Hit a PowerShell `RedirectionNotSupported` error from leaving `< >` around the GitHub URL; fixed by removing `< >`.
  - *(Add any other topics/steps from Week 1 that felt tricky here.)*
- **Next week (Week 2):**
  - Build `geometry.py`, write and run automatic `pytest` tests (`tests/test_geometry.py`), export `tables/geometry_AR10.csv` + `figures/geometry.png`, run `warmup_vm.py`, hold supervisor meeting, and start the literature table.
