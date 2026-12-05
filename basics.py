S = 160.0                          # wing area [m^2]
AR = 10.0                          # aspect ratio
TR = 0.6                           # taper ratio

b = (AR * S) ** 0.5                # span [m] (** 0.5 means square root)
c_root = 2 * S / (b * (1 + TR))    # root chord [m]

print(f"Span = {b:.1f} m")
print(f"Root chord = {c_root:.1f} m")