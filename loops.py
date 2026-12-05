S, TR = 160.0, 0.6

for AR in [8, 10, 12, 14]:
    b = (AR * S) ** 0.5
    c_root = 2 * S / (b * (1 + TR))
    print(f"AR={AR}  span={b:.1f} m  root chord={c_root:.2f} m")
    if b >= 36:
        print("   -> exceeds the 36 m Code C limit")