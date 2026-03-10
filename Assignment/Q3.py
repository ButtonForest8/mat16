# Eulers and exact diagrams for the Bass model

import numpy as np
import matplotlib.pyplot as plt

#params

p = 0.05
q = 1
t0 = 0
F0 = 0 #initial value
T = 10
N = 20 

# setop
dt = T / N
time = np.zeros(N + 1)
F = np.zeros(N + 1)
time[0] = t0
F[0] = F0

#euler method to solve dF/dt = (p + qF)(1-F)
for i in range(0, N):
    time[i+1] = time[i]+dt
    F[i+1] = F[i]+(p+q*F[i])*(1-F[i])*dt
    
#the exact solution #booya
N1 = 20
dt1 = T / N1
time_exact = np.zeros(N1+1)
F_exact = np.zeros(N1+1)
time_exact[0] = t0
F_exact[0] = F0
for i in range(0, N1):
    time_exact[i+1]=time_exact[i]+dt1
    F_exact[i+1]=(1 - np.exp(-(p + q)*time_exact[i+1])) /(1 + (q/p) * np.exp(-(p+q) * time_exact[i+1]))

#plot
plt.plot(time, F, "b", label="Euler solution")
plt.plot(time_exact, F_exact, "black", label="Exact solution (3)") 
plt.legend(fontsize=14)
plt.title("Bass Model", fontsize=16)
plt.xlabel("Time")
plt.ylabel("Fraction of adopters")
plt.show()