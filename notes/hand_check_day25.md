# Day 25: `size_covers` Three Checks & 40% Semi-Span Hand Check

## 1. The Three Structural Checks in `size_covers`
At every spanwise station, `size_covers` scans candidate stringer ply counts `n_st` (from `n_min_st = 8` to `90`) and picks the lightest `(n_s, n_st)` pair per cover that passes all three checks:

1. **Strain limit ($\varepsilon \le 3500\text{ }\mu\varepsilon$):**
   $$t_{\text{req}} = \frac{N_x}{\varepsilon_{\text{allow}} E_x}, \qquad t_s \ge \max\!\left(n_{\min} t_{\text{ply}},\; t_{\text{req}} - a\right)$$
   where $a = \dfrac{N A_{\text{st}}}{w}$ is the smeared stringer thickness per cover and $A_{\text{st}} = t_{\text{st}}(h_w + b_f)$.
2. **Local skin buckling between stringers ($p = w / (N + 1)$):**
   $$\sigma_0 = \frac{N_x}{t_{s0} + a}, \qquad t_{\text{buck}} = p\sqrt{\frac{\sigma_0}{K}}, \qquad n_s = \left\lceil\frac{\max(t_{s0}, t_{\text{buck}})}{t_{\text{ply}}}\right\rceil$$
   Ensuring the simply supported orthotropic skin bay between adjacent stringers does not buckle under $\sigma_0$.
3. **Stringer Euler column buckling over one rib pitch ($L = 0.75\text{ m}$):**
   $$\sigma = \frac{N_x}{t_s + a}, \qquad P_{\text{cr}} = \frac{\pi^2 E_x (I_{\text{unit}}\, t_{\text{st}})}{L^2}, \qquad \text{require } \sigma A_{\text{st}} \le P_{\text{cr}}$$
   Using a pinned-pinned T-section stringer (`hw = 0.050 m`, `bf = 0.035 m`).

---

## 2. Hand Check at ~40% Semi-Span (`idx = 16`, $N = 8$, $m_{\text{wing}} = 5\text{ t}$)
- **Station position:** $y = 8.205\text{ m}$ ($41.0\%$ of $s = 20\text{ m}$)
- **Box width:** $w = 2.0897\text{ m}$
- **Cover running load:** $N_x = 4{,}035{,}622.5\text{ N/m}$ ($4.0356\text{ MN/m}$)
- **Laminate stiffness & limits:** $E_x = 92.4026\text{ GPa}$, $\varepsilon_{\text{allow}} = 3500 \times 10^{-6}$, $t_{\text{ply}} = 0.181\text{ mm}$
- **Starter `size_covers` output:** $n_s = 53\text{ plies}$ ($t_s = 9.5930\text{ mm}$), $n_{\text{st}} = 49\text{ plies}$ ($a = 2.8860\text{ mm}$)

### Step-by-step hand calculation
$$t_{\text{req}} = \frac{N_x}{\varepsilon_{\text{allow}}\, E_x} = \frac{4{,}035{,}622.5}{0.0035 \times 92.4026 \times 10^9} = 0.0124784\text{ m} = \mathbf{12.4784\text{ mm}}\ (\approx 68.94\text{ plies})$$

Comparing with the code's total smeared cover thickness:
$$t_s + a = 9.5930\text{ mm} + 2.8860\text{ mm} = \mathbf{12.4790\text{ mm}}$$

- **Difference:** $|12.4790 - 12.4784| / 12.4784 = \mathbf{0.005\%}$ (**well within the 1% target**).
- **Physical takeaway:** At 41% semi-span, the strain limit governs the total cover area ($t_s + a \approx t_{\text{req}}$), while the two buckling checks determine how thickness is split between skin (`53` plies) and stringers (`49` plies).
