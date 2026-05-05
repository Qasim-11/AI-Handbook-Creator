import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

# Create assets directory if it doesn't exist
if not os.path.exists('assets'):
    os.makedirs('assets')

sns.set_theme(style="whitegrid")

def save_plot(name):
    plt.tight_layout()
    plt.savefig(f'assets/{name}.png', dpi=300, bbox_inches='tight')
    plt.close()

# 1. Outlier Effect on Linear Regression (Slide 16)
plt.figure(figsize=(6, 4))
x = np.array([2, 3, 4, 5, 6])
y = np.array([50, 55, 65, 70, 80])
# Outlier
x_outlier = np.append(x, 20)
y_outlier = np.append(y, 30)

plt.scatter(x, y, color='blue', label='Normal Data')
plt.scatter(20, 30, color='red', marker='x', s=100, label='Outlier')

# Fit lines
m, b = np.polyfit(x, y, 1)
plt.plot(np.linspace(2, 20, 100), m*np.linspace(2, 20, 100) + b, color='green', linestyle='--', label='Fit w/o Outlier')

m2, b2 = np.polyfit(x_outlier, y_outlier, 1)
plt.plot(np.linspace(2, 20, 100), m2*np.linspace(2, 20, 100) + b2, color='orange', label='Fit w/ Outlier')

plt.title('How Outliers Distort Models', fontweight='bold')
plt.xlabel('Study Hours')
plt.ylabel('Exam Score')
plt.legend()
save_plot('ch5_outlier_distortion')

# 2. Min-Max vs Z-Score Scaling (Intuitive)
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(12, 4))
data = np.random.normal(50, 20, 1000)

# Original
sns.histplot(data, ax=ax1, color='gray')
ax1.set_title('Original Data\n(Range: ~0 to 100)')

# Min-Max
min_max = (data - data.min()) / (data.max() - data.min())
sns.histplot(min_max, ax=ax2, color='skyblue')
ax2.set_title('Min-Max Scaled\n(Range: 0 to 1) ')

# Z-Score
z_score = (data - data.mean()) / data.std()
sns.histplot(z_score, ax=ax3, color='salmon')
ax3.set_title('Z-Score Normalized\n(Mean=0, Std=1)')

save_plot('ch5_scaling_comparison')

# 3. PCA Concept: Projecting to 1D (Slide 59)
plt.figure(figsize=(6, 4))
np.random.seed(42)
x_pca = np.random.normal(0, 1, 100)
y_pca = 0.8 * x_pca + np.random.normal(0, 0.2, 100)
plt.scatter(x_pca, y_pca, alpha=0.6, color='purple')
# Draw PC1
plt.arrow(0, 0, 1.5, 1.2, head_width=0.1, head_length=0.1, fc='red', ec='red', label='PC1 (Max Variance)')
plt.title('PCA: Finding the Principal Component', fontweight='bold')
plt.legend()
save_plot('ch5_pca_concept')

# 4. GIGO Diagram (Slide 65) - Improved robust design
fig, ax = plt.subplots(figsize=(8, 2.5))
ax.text(0.15, 0.5, 'Bad Data\n(Garbage In)', fontsize=14, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffcccc', edgecolor='#ff6666', linewidth=2))
ax.annotate('', xy=(0.38, 0.5), xytext=(0.28, 0.5),
            arrowprops=dict(facecolor='#444444', shrink=0.05, width=3, headwidth=12))
ax.text(0.5, 0.5, 'ML Model', fontsize=14, ha='center', va='center', fontweight='bold',
        bbox=dict(boxstyle='square,pad=0.6', facecolor='#e6f2ff', edgecolor='#66b3ff', linewidth=2))
ax.annotate('', xy=(0.72, 0.5), xytext=(0.62, 0.5),
            arrowprops=dict(facecolor='#444444', shrink=0.05, width=3, headwidth=12))
ax.text(0.85, 0.5, 'Bad Results\n(Garbage Out)', fontsize=14, ha='center', va='center',
        bbox=dict(boxstyle='round,pad=0.5', facecolor='#ffcccc', edgecolor='#ff6666', linewidth=2))
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
ax.set_axis_off()
plt.title('The GIGO Principle (Garbage In, Garbage Out)', fontweight='bold')
save_plot('ch5_gigo_principle')

print("Chapter 5 specific plots generated.")
