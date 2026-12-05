import os                            # lets Python create folders if needed
import numpy as np                   # numerical arrays (here for linspace and array math)
import matplotlib.pyplot as plt      # plotting library for figures


def chord(y, b, TR, S):
    """Return local chord [m] at spanwise station(s) y [m] for a linearly tapered wing."""
    c_root = 2 * S / (b * (1 + TR))              # root chord (y = 0) from wing area S
    return c_root * (1 - (1 - TR) * 2 * y / b)   # linear taper from c_root to TR * c_root


# Reference wing parameters (AR = 10, S = 160 m^2 -> span b = 40 m)
b, TR, S = 40.0, 0.6, 160.0

y = np.linspace(0, b / 2, 40)        # 40 evenly spaced stations from root (0) to tip (20 m)
c = chord(y, b, TR, S)               # array math: evaluates chord at all 40 stations at once

# Make sure the output folder exists before saving the image
os.makedirs("figures", exist_ok=True)

# Plot chord vs spanwise position with axis units and save at 200 DPI
plt.plot(y, c)
plt.xlabel("Spanwise position y [m]")
plt.ylabel("Chord [m]")
plt.title("Chord distribution, AR = 10")
plt.savefig("figures/chord.png", dpi=200)  # save before plt.show() so the figure is not cleared
plt.show()                                 # open the interactive plot window