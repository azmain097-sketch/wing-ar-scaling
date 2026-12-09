# Week 7: Verification & Honest Validation

## Session 2 – Base-Paper Trend Checks at $AR = 10$ ($TR = 0.6$, $t/c = 0.12$)
Script: `verify_trends_w7s2.py` (using frozen `KAPPA = 2.6`, plus `kappa = 1.0` check for stringer count).

| Base-paper trend ($AR = 10$) | Observed model result | Verdict | Physical / model reason |
| --- | --- | --- | --- |
| **(a) Stringer optimum near `8`** | `N* = 8` (`4923.9 kg`) at `kappa = 1.0`; `N* = 9` (`11668.0 kg`) at `kappa = 2.6` (with `N = 8, 11` within `3.6–5.1%`). | **Matched** | Balances skin buckling (`p = w/(N+1)`) against added stringer weight; discrete plies & 4 zones keep the optimum flat near `8–9`. |
| **(b) Rib count `22–31` has small effect** (`rib_pitch = 20 / (ribs - 1)`) | For `25, 28, 31` ribs (`pitch = 0.833, 0.741, 0.667 m`), mass varies by only `2.59%` (`11,403–11,699 kg`, `N* = 9`). At `22` ribs (`pitch = 0.952 m`), `size_covers` raises `ValueError` (infeasible). | **Partly matched** | Matches weak sensitivity (`2.6%`) across `25–31` ribs, but `22` ribs exceeds Euler column buckling (`P_cr ∝ 1/L^2`) for the fixed `50 × 35 mm` T-stringer capped at `90` plies. |
| **(c) Front spar `10–25%` chord gives extra mass beyond `15% c`** | Mass *decreases* monotonically as `x_fs` moves aft (`11,926 kg` at `10%` → `11,668 kg` at `15%` → `11,524 kg` at `20%` → `11,378 kg` at `25%`). | **Not matched** | `geometry.py` holds box height `h = k_h*(t/c)*c` independent of `x_fs` and omits torsion. With fixed `h`, narrowing `w` shrinks bay pitch `p = w/(N+1)` and improves skin buckling while total axial force `M/h` is unchanged—an explicit limitation of constant-height, zero-torsion box geometry. |
