import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D

# Create the figure and 3D axis
fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Define the range for theta
theta = np.linspace(0, 2 * np.pi, 1000)

# Calculate sin(theta) and cos(theta)
sin_theta = np.sin(theta)
cos_theta = np.cos(theta)

# Create a meshgrid for theta and a dummy variable (to create a 2D surface in 3D space)
Theta, Dummy = np.meshgrid(theta, np.linspace(0, 1, 10))

# Repeat sin and cos for the dummy variable to create surface data
Sin_Theta = np.sin(Theta)
Cos_Theta = np.cos(Theta)

# Plot the surface
ax.plot_surface(Theta, Sin_Theta, Cos_Theta, cmap='viridis', alpha=0.7)

# Labels and title
ax.set_xlabel(r'$\theta$')
ax.set_ylabel(r'$\sin(\theta)$')
ax.set_zlabel(r'$\cos(\theta)$')
ax.set_title('3D Surface Plot of $\sin(\theta)$ and $\cos(\theta)$ as Functions of $\theta$')

plt.show()
