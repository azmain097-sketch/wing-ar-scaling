# Week 10: Mission Coupling, Span Scenarios, and Monte Carlo

## Session 2 – Fuel Burn vs Aspect Ratio (`Option B: S = 160 m² fixed`)
Scripts: `mission.py` (`explicit_mass_law`: $350.23\,AR^{1.0337}\,TR^{0.3348}\,(t/c)^{-0.6353} \cdot (\text{MTOW} / \text{MTOW}_{\text{ref}})$ at $TR = 0.6$, $t/c = 0.12$) and `run_mission_w10s2.py`.
Parameter set (midpoint of `PARAMS`): $C_{D0} = 0.021$, $e = 0.83$, $c_T = 1.55 \times 10^{-4}\text{ s}^{-1}$, $R = 5{,}000\text{ km}$.
Table saved to `tables/fuel_vs_ar_w10s2.csv`; figure saved to `figures/fuel_vs_ar.png`.

| $AR$ | Span $b$ [m] | $L/D$ | Wing-box mass [kg] | MTOW [kg] | Mission fuel [kg] | Fuel change vs `AR = 8` |
| --- | --- | --- | --- | --- | --- | --- |
| `8.0` | `35.78` | `15.49` | `9,322.6` | `93,656.7` | `19,334.0` | `0.0%` |
| `9.0` | `37.95` | `16.25` | `10,593.8` | `94,228.1` | `18,634.2` | `-3.6%` |
| `10.0` | `40.00` | `16.93` | `11,911.2` | `95,012.6` | `18,101.4` | `-6.4%` |
| `11.0` | `41.95` | `17.57` | `13,275.8` | `95,962.0` | `17,686.1` | `-8.5%` |
| `12.0` | `43.82` | `18.15` | `14,689.4` | `97,046.7` | `17,357.2` | `-10.2%` |
| `13.0` | `45.61` | `18.71` | `16,153.8` | `98,247.0` | `17,093.3` | `-11.6%` |
| `14.0` | `47.33` | `19.25` | `17,671.6` | `99,552.0` | `16,880.6` | **`-12.7%`** |

### Key Observation
- Within `AR = 8–14`, raising aspect ratio lifts $L/D$ from `15.49` to `19.25`, cutting mission fuel burn monotonically from `19,334 kg` to `16,881 kg` (`-12.7%`, saving `2,453 kg` of fuel), even though wing-box mass nearly doubles (`9.32 t → 17.67 t`) and MTOW grows by `5.90 t`.
- Because `mass` scales nearly linearly with $AR$ ($a = 1.0337$) without aeroelastic flutter/torsion penalties, the unconstrained minimum lies well above `AR = 14` (near `AR = 23.1`), so inside the model's `AR = 8–14` domain the fuel optimum sits at the upper bound (`AR = 14.0`) unless restricted by airport span limits.

---

## Session 3 – ICAO Airport Span Scenarios (`Code C` vs `Code D` at $S = 160\text{ m}^2$)
Script: `span_scenarios_w10s3.py`; saved to `tables/span_scenarios_w10s3.csv`.

| Scenario | $AR_{\text{opt}}$ | Span $b$ [m] | $L/D$ | Wing mass [kg] | MTOW [kg] | Fuel [kg] | Fuel vs `AR=10` |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Reference `AR = 10` baseline | `10.0` | `40.00` | `16.93` | `11,911.2` | `95,012.6` | `18,101.4` | `0.00%` |
| **ICAO Code C ($b < 36\text{ m}$)** | **`8.1`** | `36.00` | `15.57` | `9,447.6` | `93,702.3` | `19,254.5` | **`+6.37%`** |
| **ICAO Code D ($b < 52\text{ m}$, in-domain)** | **`14.0`** | `47.33` | `19.25` | `17,671.6` | `99,552.0` | `16,880.6` | **`-6.74%`** |
| *ICAO Code D ($b = 52\text{ m}$, extrap.)* | *`16.9`* | *`52.00`* | *`20.71`* | *`22,398.2`* | *`103,866.1`* | *`16,468.1`* | *`-9.02%`* |

- **Scenario takeaway:** Under an ICAO Code C gate limit ($b < 36\text{ m}$), fixed-wing span caps aspect ratio at $AR \le 8.1$, increasing fuel burn by `+6.37%` relative to `AR = 10` (`+14.06%` relative to `AR = 14`). Under Code D ($b < 52\text{ m}$), the span cap (`AR <= 16.9`) does not bind inside our `AR = 8–14` domain, saving `6.74%` fuel relative to `AR = 10`. *(The `AR = 16.9` row is italicized because it extrapolates beyond the `AR = 8–14` structural dataset.)*

---

## Session 4 – Monte Carlo Uncertainty (`n = 1,500`, `sigma_fit = 0.0129`, `seed = 42`)
Script: `monte_carlo_w10s4.py`; figure: `figures/monte_carlo_mission.png` (`126.5 KB`).
Sampled uniformly over `CD0 ∈ [0.018, 0.024]`, `e ∈ [0.78, 0.88]`, `cT ∈ [1.4e-4, 1.7e-4] s⁻¹` and normally over explicit mass-law relative error $\varepsilon \sim \mathcal{N}(0,\; 0.0129^2)$ (measured from the 50-design hold-out residuals).

| Metric | Median | 5–95% band | Interpretation |
| --- | --- | --- | --- |
| **In-domain `AR_opt` (`AR ∈ [8, 14]`)** | **`14.00`** | **`[14.00, 14.00]`** | Every Monte Carlo draw lowers fuel all the way to the upper bound `AR = 14.0` (allowed under Code D). |
| Fuel burn at `AR = 10` [kg] | `17,962.9` | `[15,653.8, 20,675.9]` | Uncertainty driven mainly by `cT`, `CD0`, and `e` ranges. |
| Fuel burn at `AR = 14` [kg] | `16,740.2` | `[14,561.1, 19,335.5]` | Consistently lower than `AR = 10` across all draws. |
| Fuel saving (`AR = 14` vs `AR = 10`) | **`6.78%`** | **`[6.13%, 7.46%]`** | Tightly constrained relative benefit despite aerodynamic uncertainty. |
| Fuel saving (`AR = 14` vs Code C `8.1`) | **`12.38%`** | **`[11.27%, 13.57%]`** | Penalty of a `36 m` Code C gate cap vs `AR = 14`. |
| *Exploratory `AR_opt` (`AR ∈ [8, 30]`, extrap.)* | *`23.20`* | *`[22.60, 23.80]`* | *Far outside `AR = 8–14` structural fit and `52 m` Code D span cap (`AR = 16.9`); static model omits aeroelastic/flutter penalties.* |
