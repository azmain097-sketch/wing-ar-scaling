# Week 10 Notes (Mission Coupling, Span Scenarios, Monte Carlo & Chapter 6)

## Summary of Sessions 1–5
- **Session 1 (`mission.py`, `notes/mission_assumptions.md`):** Justified every parameter in `PARAMS` against ISA (`35,000 ft`), Raymer (2018), and Ziakos & Cini (2026) (`R = 5,000 km`, `V = 231 m/s`, `payload = 19 t`, `other_oew = 46 t`, `reserve = 6%`).
- **Session 2 (`run_mission_w10s2.py`, `figures/fuel_vs_ar.png`):** Plugged in `explicit_mass_law`; fuel burn drops monotonically from `19,334 kg` (`AR=8`) to `16,881 kg` (`AR=14`, `-12.7%`).
- **Session 3 (`span_scenarios_w10s3.py`, `tables/span_scenarios_w10s3.csv`):** Code C (`b < 36 m`) caps `AR <= 8.1` (`+6.37%` fuel vs `AR=10`), whereas Code D (`b < 52 m`) permits `AR = 14.0` (`-6.74%` fuel vs `AR=10`).
- **Session 4 (`monte_carlo_w10s4.py`, `figures/monte_carlo_mission.png`):** Using `sigma_fit = 0.0129` (`1,500` draws), in-domain `AR_opt = 14.00` (`5–95%: [14.00, 14.00]`), saving `6.78%` (`[6.13%, 7.46%]`) vs `AR=10` and `12.38%` (`[11.27%, 13.57%]`) vs Code C.
- **Session 5 (`notes/chapter6_mission.md`):** Drafted Chapter 6 (Mission & Fuel-Optimal AR).

## Next Week (Week 11 – Discussion, Limitations, Full Draft & Gate 3)
- Write Discussion comparing scaling laws against Ziakos & Cini (2026), Raymer/Torenbeek, and related literature.
- Finalize Limitations using only Appendix C claim wording.
- Check Taflan et al. (2024) external comparison (or document data availability).
- Write Abstract, Introduction final text, and Conclusions; verify every number against tables; assemble full draft + APA 7 references (**Gate 3**).
