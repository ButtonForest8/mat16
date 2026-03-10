# Butterfly spread payoff diagram

import numpy as np
import matplotlib.pyplot as plt

# K1: 100, K2: 150, K3: 200

S = np.linspace(0, 250, 1000)
payoff = np.maximum(S-100, 0) - 2*np.maximum(S-150, 0) + np.maximum(S-200, 0)
plt.figure(figsize = (10, 6))
plt.plot(S, payoff, color = "black")
plt.title("Butterfly Spread Payoff Diagram", fontsize = 16)
plt.xlabel("Asset price at maturity", fontsize = 14)
plt.ylabel("Payoff", fontsize = 14)
plt.show()

