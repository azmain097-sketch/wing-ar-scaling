# Week 10: Mission Coupling Assumptions (`mission.py` `PARAMS`)

One-way Breguet mission coupling at fixed wing area $S = 160\text{ m}^2$ (Option B). Every placeholder in `starter/mission.py` has been replaced with a justified value consistent with a $\sim 95\text{–}98\text{ t}$ subsonic jet transport (`WS ≈ 5,850–6,000 N/m²`).

| Parameter | Value / Range | Unit | Justification & Source |
| --- | --- | --- | --- |
| `S` | `160.0` | `m²` | Fixed reference planform area (Ziakos & Cini, 2026). |
| `rho` | `0.380` | `kg/m³` | ISA standard atmospheric density at `35,000 ft` (`10,668 m`, `T = 218.8 K`). |
| `V` | `231.0` | `m/s` | Cruise Mach `0.78` at `35,000 ft` (`0.78 × 296.5 m/s = 231.3 m/s`, Raymer, 2018). |
| `R` | `5.0e6` | `m` | `5,000 km` (`~2,700 nmi`) medium/long single-aisle transport mission; closes `MTOW ≈ 95.4 t` (`WS ≈ 5,851 N/m²`, `19.0%` fuel fraction), matching the structural load model. |
| `payload` | `19000.0` | `kg` | `~190` passengers + baggage at `~100 kg/pax` (Raymer, 2018, Ch. 3/15). |
| `other_oew` | `46000.0` | `kg` | Non-wing operating empty weight (fuselage, empennage, landing gear, propulsion, systems); yields total `OEW / MTOW ≈ 0.61` (typical `0.55–0.62`, Raymer, 2018). |
| `reserve` | `0.06` | — | `6%` reserve & trapped-fuel allowance (Raymer, 2018, Ch. 3). |
| `CD0` | `(0.018, 0.024)` | — | Clean subsonic jet transport zero-lift drag range (Raymer, 2018, Ch. 12). |
| `e` | `(0.78, 0.88)` | — | Oswald span efficiency factor range for swept transport wings with modern tip/winglet design (Raymer, 2018, Ch. 12). |
| `cT` | `(1.4e-4, 1.7e-4)` | `1/s` | High-bypass turbofan cruise TSFC `0.50–0.61 lb/(lbf·hr)` converted to SI (`0.50/3600` to `0.61/3600 s⁻¹`, Raymer, 2018, Table 10.1). |
