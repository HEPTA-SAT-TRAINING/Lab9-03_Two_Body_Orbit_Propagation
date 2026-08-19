import numpy as np
from scipy.integrate import odeint
import matplotlib.pyplot as plt
import matplotlib.animation as animation


# Two-body problem motion equations
def func(x, t):
    GM = 398600.4354360959   # Earth's gravitational constant, km^3/s^2
    r = np.linalg.norm(x[0:3])

    dxdt = [
        x[3],
        x[4],
        x[5],
        -GM * x[0] / r**3,
        -GM * x[1] / r**3,
        -GM * x[2] / r**3
    ]

    return dxdt


# Initial position (x, y, z) [km] and velocity (vx, vy, vz) [km/s]
x0 = [8000, 0, 0, 0, 0, 7.5]   # Polar orbit
x1 = [6771, 0, 0, 0, 7.8, 0]   # Inclination = 0 deg

# Time
t = np.linspace(0, 86400, 1000)  # 1 day orbit propagation


# Numerical calculation of differential equations
sol0 = odeint(func, x0, t)
sol1 = odeint(func, x1, t)


# Create figure
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")

# Draw Earth as a blue sphere
earth_radius = 6371   # km
u, v = np.mgrid[0:2*np.pi:20j, 0:np.pi:10j]
x = earth_radius * np.cos(u) * np.sin(v)
y = earth_radius * np.sin(u) * np.sin(v)
z = earth_radius * np.cos(v)

ax.plot_surface(x, y, z, color="blue", alpha=0.3)


# Plot the orbits
im1 = ax.plot(sol0[:, 0], sol0[:, 1], sol0[:, 2], "k-",
              lw=1.5, label="Polar Orbit")
im2 = ax.plot(sol1[:, 0], sol1[:, 1], sol1[:, 2], "b-",
              lw=1.5, label="Inclination = 0°")

ax.set_xlabel("X [km]")
ax.set_ylabel("Y [km]")
ax.set_zlabel("Z [km]")
ax.legend(loc="upper left", fontsize=10)


# Create animation frames
ims = []
for i in range(0, 99, 2):
    im1 = ax.plot(sol0[i, 0], sol0[i, 1], sol0[i, 2],
                  "o", color="r", markersize=10, lw=1.5, alpha=0.6)
    im2 = ax.plot(sol1[i, 0], sol1[i, 1], sol1[i, 2],
                  "o", color="r", markersize=10, lw=1.5, alpha=0.6)
    ims.append([im1[0], im2[0]])


# Create and save the animation
ani = animation.ArtistAnimation(fig, ims, interval=100)
ani.save("orbit2.gif", writer="pillow")

plt.show()
