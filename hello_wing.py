import numpy as np

S = 160.0                      # wing area [m^2]
AR = 10.0                      # aspect ratio
b = np.sqrt(AR * S)            # span [m]
print("Span =", b, "m")        # expect 40.0
