import numpy as np
import matplotlib.pyplot as plt

np.random.seed(1)

#parameters
r = 0.02
theta = 1
mu = 0.02
sigma = 0.05
R0 = 0.02 #R0 = mu
t0 = 0
M0 = 1
T = 10
paths = 250
steps = 5000


deltat = T / steps#

# euler computation for the bank account value

def GeneratePathsOU(paths, steps, T, r, theta, mu, sigma, R0, M0):
    time = np.zeros(steps + 1)
    Z = np.random.normal(0, 1, (paths, steps)) #our base for W(t)
    R = np.zeros((paths, steps + 1)) 
    M = np.zeros((paths, steps + 1))
    time[0] = t0
    R[:, 0] = R0
    M[:, 0] = M0
    for i in range(0, steps):
        R[:, i+1] = R[:, i] + theta * (mu - R[:, i]) * deltat + sigma * np.sqrt(deltat) * Z[:, i]
        M[:, i+1] = M[:, i] + (deltat * R[:, i] * M[:, i]) #bank account balance. (MZ Quakez fire in the booth niche reference)
        time[i+1] = time[i] + deltat 
    paths = {"time": time, "M": M}
    return paths

#plotz

#avg path plot
paths = GeneratePathsOU(paths, steps, T, r, theta, mu, sigma, R0, M0)
timeGrid = paths["time"]
M = paths["M"]
plt.figure(1)
mean_M = np.mean(M[:], axis=0)
plt.plot(timeGrid, mean_M)
plt.grid()
plt.title("Mean of all paths (stochastic)")
plt.xlabel("Time")
plt.ylabel("Mean bank account value")
#plt.show()



# rate = 0.02:

for i in range(0, steps):
    M[:, i+1] = M[:, i] + (deltat * r * M[:, i])

#plot
plt.figure(2)
mean_M_c = np.mean(M[:], axis=0)
plt.plot(timeGrid, mean_M_c)
plt.grid()
plt.title("Mean of the constant path")
plt.xlabel("Time")
plt.ylabel("Mean bank account value")
#plt.show()


#plot with both:
plt.figure(3)
plt.plot(timeGrid, mean_M, label="Stochastic r")
plt.plot(timeGrid, mean_M_c, label="Constant r", color="red")
plt.grid()
plt.title("Mean of all paths")
plt.xlabel("Time")
plt.ylabel("Mean bank account value")
plt.legend()
#plt.show()

# ratio of stochastic to constant:
plt.figure(4)
plt.plot(timeGrid, mean_M / mean_M_c)
plt.grid()
plt.title("Ratio of avg stochastic to constant")
plt.xlabel("Time")
plt.ylabel("Value")
plt.show()