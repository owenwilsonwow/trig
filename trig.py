import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Create the figure and axis
fig, ax = plt.subplots(2, 1, figsize=(10, 10))
theta = np.linspace(0, 2 * np.pi, 1000)

# Plot the unit circle
circle = plt.Circle((0, 0), 1, color='lightblue', fill=False)
ax[0].add_artist(circle)
ax[0].set_xlim(-1.5, 1.5)
ax[0].set_ylim(-1.5, 1.5)
ax[0].set_aspect('equal')

# Plot sin and cos functions
ax[1].plot(theta, np.sin(theta), label=r'$\sin(\theta)$', color='blue')
ax[1].plot(theta, np.cos(theta), label=r'$\cos(\theta)$', color='red')
ax[1].set_xlim(0, 2 * np.pi)
ax[1].set_ylim(-1.5, 1.5)
ax[1].axhline(0, color='black', linewidth=0.5)
ax[1].axvline(0, color='black', linewidth=0.5)
ax[1].grid(True)
ax[1].legend()

# Initialize a point on the circle and corresponding lines on the plots
point, = ax[0].plot([], [], 'bo')
line_sin, = ax[1].plot([], [], 'bo')
line_cos, = ax[1].plot([], [], 'ro')
increment_line, = ax[1].plot([], [], 'g--')

# Initialization function for the animation
def init():
    point.set_data([], [])
    line_sin.set_data([], [])
    line_cos.set_data([], [])
    increment_line.set_data([], [])
    return point, line_sin, line_cos, increment_line

# Update function for the animation
def update(frame):
    angle = frame
    x = np.cos(angle)
    y = np.sin(angle)

    # Update the point on the circle
    point.set_data(x, y)
    
    # Update the lines on the sine and cosine plots
    line_sin.set_data(angle, y)
    line_cos.set_data(angle, x)

    # Calculate and plot the increment
    next_angle = angle + 0.1
    next_y = np.sin(next_angle)
    increment_line.set_data([angle, next_angle], [y, next_y])

    return point, line_sin, line_cos, increment_line

# Create the animation
ani = FuncAnimation(fig, update, frames=np.linspace(0, 2 * np.pi, 200), init_func=init, blit=True)

plt.show()