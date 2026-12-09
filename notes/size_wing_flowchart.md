# Day 36: `size_wing` Flowchart, Output Walkthrough, and Damping

## 1. Flowchart of `size_wing` (`sizing.py`)

```mermaid
flowchart TD
    A["Inputs: AR, TR, tc, S=160, overrides"] --> B["Build geometry (wing_geometry) & laminate properties (laminate_props)"]
    B --> C["Initial guess: m_wing = 0.12 * MTOW (~11.7 t), fix N0 = 10 stringers"]
    C --> D["Loop (up to 60 iters): compute ultimate V, M using m_wing"]
    D --> E["Size wing at N0 = 10 -> new_mass = 2 * kappa * integral(m_tot)"]
    E --> F{"|new_mass - m_wing| / m_wing < 1%?"}
    F -- "No" --> G["Damped update: m_wing = 0.7 * m_wing + 0.3 * new_mass"]
    G --> D
    F -- "Yes (converged = True)" --> H["Freeze converged loads V, M"]
    H --> I["Scan N = 6..20 stringers -> call wing_mass_given_loads for each N"]
    I --> J["Pick lightest wing -> N_star, mass, f_min, breakdown"]
```

---

## 2. Why Damping (`0.7 * m_wing + 0.3 * new_mass`) Is Needed (Viva Drill)
- Wing structure weight $m_{\text{wing}}$ acts downward and **relieves** bending moment: heavier wing guess $\to$ lower bending moment $\to$ thinner plies $\to$ lighter `new_mass` (negative feedback).
- Because ply counts are **discrete** (`0.181 mm` steps) and grouped into `4` zones, an undamped update (`m_wing = new_mass`) can bounce back and forth across a ply-step threshold without settling within `1%`.
- Taking only `30%` of the new step (`0.7 * old + 0.3 * new`) smooths out the jump so the loop converges reliably (in `11` iterations for `AR = 10`), and fixing `N0 = 10` during Step 1 avoids `N*` flip-flopping mid-loop (Appendix D Viva Drill #9).

---

## 3. Reading `python sizing.py` Output Line by Line
Run: `python sizing.py` (`0.01 s`):
- `'mass': 4923.92 kg` — total structural mass for **both** wings (including `kappa = 1.0`).
- `'N_star': 8` — stringer count per cover (in `6..20`) that gave the lowest mass.
- `'f_min': 0.02917` (`2.92%`) — share of cover area whose pre-zoning skin thickness is $\le 8$ plies.
- `'converged': True` (`'iterations': 11`) — relief loop settled within `1%` in 11 steps.
- `'breakdown'` — `covers: 4398.27 kg`, `webs: 322.18 kg`, `caps: 18.42 kg`, `ribs: 185.06 kg` (sum = `4923.92 kg`).
