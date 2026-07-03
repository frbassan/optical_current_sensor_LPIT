import numpy as np
import matplotlib.pyplot as plt

# Parameters
theta_F = np.pi/6  # Faraday Rotation (30 degrees)

# Vectors
# Input unit vector (Up: 0, 1)
# Rotated vector (sin(theta_F), cos(theta_F))
vec_in = [0, 1]
vec_rot = [np.sin(theta_F), np.cos(theta_F)]

# Figure Configuration (1x3)
fig, axs = plt.subplots(1, 3, figsize=(15, 5))
plt.subplots_adjust(wspace=0.3)

# 1. Input Vector
axs[0].arrow(0, 0, vec_in[0], vec_in[1], head_width=0.15, head_length=0.15, fc='blue', ec='blue', width=0.03, length_includes_head=True)
axs[0].set_xlim(-2, 2); axs[0].set_ylim(-2, 2)
axs[0].set_title("1. Input Vector (Linear)")
axs[0].set_aspect('equal'); axs[0].grid(True)

# 2. Faraday Rotation (Phasors)
axs[1].arrow(0, 0, vec_in[0], vec_in[1], head_width=0.15, head_length=0.15, fc='blue', ec='blue', width=0.03, length_includes_head=True, label='Input')
axs[1].arrow(0, 0, vec_rot[0], vec_rot[1], head_width=0.15, head_length=0.15, fc='purple', ec='purple', width=0.03, length_includes_head=True, label='Rotated')
# Rotation arc with LaTeX formatting
arc_t = np.linspace(0, theta_F, 50)
axs[1].plot(0.5*np.sin(arc_t), 0.5*np.cos(arc_t), color='black')
axs[1].text(0.1, 0.6, r'$\theta_F$', fontsize=14) 
axs[1].set_xlim(-2, 2); axs[1].set_ylim(-2, 2)
axs[1].set_title(r"2. Faraday Rotation ($\theta_F$)")
axs[1].set_aspect('equal'); axs[1].grid(True)
axs[1].legend(fontsize='small')

# 3. Decomposition (Beam Splitter)
axs[2].arrow(0, 0, vec_rot[0], vec_rot[1], head_width=0.15, fc='purple', ec='purple', width=0.03, length_includes_head=True, label='Rotated')
axs[2].arrow(0, 0, vec_rot[0], 0, head_width=0.15, fc='red', ec='red', width=0.03, length_includes_head=True, label='Component X')
axs[2].arrow(0, 0, 0, vec_rot[1], head_width=0.15, fc='green', ec='green', width=0.03, length_includes_head=True, label='Component Y')
# Projection lines
axs[2].plot([vec_rot[0], vec_rot[0]], [0, vec_rot[1]], 'k--', alpha=0.3)
axs[2].plot([0, vec_rot[0]], [vec_rot[1], vec_rot[1]], 'k--', alpha=0.3)
axs[2].set_title("3. Decomposition (Beam Splitter)")
axs[2].set_xlim(-2, 2); axs[2].set_ylim(-2, 2)
axs[2].set_aspect('equal'); axs[2].grid(True)
axs[2].legend(fontsize='small')

plt.tight_layout()
plt.show()