# 3D Surface Plot - Pressure vs Radius vs Frequency (Figure 4)
# For Google Colab

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from matplotlib import cm

# ============================================
# 1. Generate simulated data
# ============================================

# X-axis: Window Radius (cm)
radius = np.linspace(0, 4, 50)

# Y-axis: Frequency (Hz)
frequency = np.linspace(0, 4000, 50)

# Create meshgrid
R, F = np.meshgrid(radius, frequency)

# Z-axis: Pressure Ratio [IP/Ext]
# Mathematical equation for simulated data
# Pressure Ratio = 0.1 + 0.5 * exp(-((R-2)^2)/(2*1.5^2)) * (0.8 + 0.2*sin(2*pi*F/2000))
Pressure_Ratio = 0.1 + 0.5 * np.exp(-((R - 2)**2) / (2 * 1.5**2)) * \
                 (0.8 + 0.2 * np.sin(2 * np.pi * F / 2000))

# Clip data to range [0.1, 0.6]
Pressure_Ratio = np.clip(Pressure_Ratio, 0.1, 0.6)

# ============================================
# 2. Create 3D Surface Plot
# ============================================

fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Surface plot
surf = ax.plot_surface(R, F, Pressure_Ratio, 
                       cmap=cm.plasma,
                       edgecolor='none',
                       alpha=0.9,
                       linewidth=0,
                       antialiased=True)

# Labels
ax.set_xlabel('Window Radius (cm)', fontsize=12, fontweight='bold')
ax.set_ylabel('Frequency (Hz)', fontsize=12, fontweight='bold')
ax.set_zlabel('Pressure Ratio [IP/Ext]', fontsize=12, fontweight='bold')

# Axis limits
ax.set_xlim(0, 4)
ax.set_ylim(0, 4000)
ax.set_zlim(0.1, 0.6)

# Gridlines
ax.grid(True, alpha=0.3, linestyle='--')

# Title
ax.set_title('Figure 4: 3D Surface Plot - Pressure vs Radius vs Frequency', 
             fontsize=14, fontweight='bold', pad=20)

# ============================================
# 3. Add colorbar
# ============================================

cbar = fig.colorbar(surf, ax=ax, shrink=0.5, aspect=20, pad=0.1)
cbar.set_label('Pressure Ratio', fontsize=11, fontweight='bold')
cbar.set_ticks([0.1, 0.2, 0.3, 0.4, 0.5, 0.6])

# ============================================
# 4. Set view angle
# ============================================

ax.view_init(elev=25, azim=-135)

plt.tight_layout()
plt.show()

# ============================================
# 5. Additional: 2D Contour Plot
# ============================================

fig2, ax2 = plt.subplots(figsize=(10, 6))

contour = ax2.contourf(R, F, Pressure_Ratio, levels=20, cmap=cm.plasma)
cbar2 = fig2.colorbar(contour, ax=ax2)
cbar2.set_label('Pressure Ratio [IP/Ext]', fontsize=11)

ax2.set_xlabel('Window Radius (cm)', fontsize=12)
ax2.set_ylabel('Frequency (Hz)', fontsize=12)
ax2.set_title('Contour Plot: Pressure Ratio vs Radius & Frequency', fontsize=13)
ax2.grid(True, alpha=0.3, linestyle='--')

plt.tight_layout()
plt.show()

# ============================================
# 6. Mathematical equation used for simulation
# ============================================

print("Mathematical equation for simulated Pressure Ratio:")
print("P(R, F) = 0.1 + 0.5 * exp(-((R-2)^2)/(2*1.5^2)) * (0.8 + 0.2*sin(2*pi*F/2000))")
print("")
print("Where:")
print("R = Window Radius (cm)")
print("F = Frequency (Hz)")
print("P = Pressure Ratio [IP/Ext]")

# ============================================
# 7. Template for loading your own data
# ============================================

"""
To load your own data from CSV file:

import pandas as pd
df = pd.read_csv('your_data.csv')

# Assuming columns: 'radius', 'frequency', 'pressure_ratio'
# Reshape to 2D grid (unique radius and frequency values)

unique_radius = np.unique(df['radius'])
unique_freq = np.unique(df['frequency'])
R_grid, F_grid = np.meshgrid(unique_radius, unique_freq)
P_grid = df['pressure_ratio'].values.reshape(len(unique_freq), len(unique_radius))

# Then plot using R_grid, F_grid, P_grid
"""