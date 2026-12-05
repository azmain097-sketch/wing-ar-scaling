def span(S, AR):
    """Return wingspan [m] from wing area S [m^2] and aspect ratio AR."""
    return (AR * S) ** 0.5


def chord(y, b, TR, S):
    """Return local chord [m] at spanwise station y [m]."""
    c_root = 2 * S / (b * (1 + TR))
    return c_root * (1 - (1 - TR) * 2 * y / b)


# Reference-wing check (expect 5.0 at root and 3.0 at tip)
b_ref = span(160.0, 10.0)
print("Root chord:", chord(0, b_ref, 0.6, 160.0))
print("Tip chord:", chord(b_ref / 2, b_ref, 0.6, 160.0))

print()  # blank line before the AR sweep

# AR loop using both functions
S, TR = 160.0, 0.6
for AR in [8, 10, 12, 14]:
    b = span(S, AR)
    c_root = chord(0, b, TR, S)
    c_tip = chord(b / 2, b, TR, S)
    print(f"AR={AR}  span={b:.1f} m  c_root={c_root:.2f} m  c_tip={c_tip:.2f} m")
    if b >= 36:
        print("   -> exceeds the 36 m Code C limit")