import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)

#parameters
r = 0.02
theta = 1
mu = 0.02
sigma = 0.1
R0 = 0.02 #R0 = mu
t0 = 0
M0 = 1
T = 10
paths = 250
steps = 5000

# euler computation

def GeneratePathsOU(paths, steps, T, r, theta, mu, sigma, R0):
    time = np.zeros(steps + 1)
    Z = np.random.normal(0, 1, (paths, steps)) #our base for W(t)
    R = np.zeros((paths, steps + 1)) 
    time[0] = t0
    R[:, 0] = R0
    deltat = T / steps
    for i in range(0, steps):
        R[:, i+1] = R[:, i] + theta * (mu - R[:, i]) * deltat + sigma * np.sqrt(deltat) * Z[:, i] 
        time[i+1] = time[i] + deltat 
    paths = {"time": time, "R": R}
    return paths

#plotz

#avg path plot
paths = GeneratePathsOU(paths, steps, T, r, theta, mu, sigma, R0)
timeGrid = paths["time"]
R = paths["R"]
plt.figure(1)
mean_R = np.mean(R[:], axis=0)
plt.plot(timeGrid, mean_R)
plt.grid()
plt.title("Mean of all paths")
plt.xlabel("Time")
plt.ylabel("Mean interest rate")
plt.show()

#variance plot
plt.figure(2)
var_R = np.var(R[:], axis=0)
plt.plot(timeGrid, var_R)
plt.grid()
plt.title("Variance of all paths")
plt.xlabel("Time")
plt.ylabel("Variance of the interest rate")
plt.show()

#the variance plot is quite interesting, almost seems to converge to 0.005. oh yeah because it converges mathematically. yeah nice
