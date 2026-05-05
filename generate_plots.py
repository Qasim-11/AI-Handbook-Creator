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

# --- Section 6 Distributions (The missing ones) ---

# 6.1 Binomial Distribution
plt.figure(figsize=(6, 4))
data = np.random.binomial(10, 0.5, 10000)
sns.histplot(data, kde=False, color='orange', bins=11, stat="probability")
plt.title('Binomial Distribution (n=10, p=0.5)', fontweight='bold')
plt.xlabel('Number of Successes')
save_plot('dist_binomial')

# 6.2 Poisson Distribution
plt.figure(figsize=(6, 4))
data = np.random.poisson(3, 10000)
sns.histplot(data, kde=False, color='green', bins=12, stat="probability")
plt.title('Poisson Distribution (λ=3)', fontweight='bold')
plt.xlabel('Number of Events')
save_plot('dist_poisson')

# --- Section 5 Visualization Examples ---

# 5.1.1 Box Plot Example
plt.figure(figsize=(6, 4))
df = pd.DataFrame({
    'Class': ['Group A']*100 + ['Group B']*100 + ['Group C']*100,
    'Score': np.concatenate([np.random.normal(70, 10, 100), np.random.normal(80, 5, 100), np.random.normal(60, 15, 100)])
})
sns.boxplot(x='Class', y='Score', data=df, palette='Set2')
plt.title('Box Plot: Comparing Exam Scores across Groups', fontweight='bold')
save_plot('viz_boxplot')

# 5.1.2 Scatter Plot Example
plt.figure(figsize=(6, 4))
hours = np.random.uniform(1, 10, 100)
scores = 5 * hours + 40 + np.random.normal(0, 5, 100)
plt.scatter(hours, scores, alpha=0.6, color='darkblue')
plt.title('Scatter Plot: Hours Studied vs. Exam Score', fontweight='bold')
plt.xlabel('Hours Studied')
plt.ylabel('Exam Score')
save_plot('viz_scatterplot')

# 5.2.1 Bar Chart Example
plt.figure(figsize=(6, 4))
categories = ['Electronics', 'Clothing', 'Home', 'Toys', 'Books']
sales = [150, 110, 95, 80, 65]
sns.barplot(x=categories, y=sales, palette='viridis')
plt.title('Bar Chart: Sales by Product Category', fontweight='bold')
save_plot('viz_barchart')

# 5.2.2 Pie Chart Example
plt.figure(figsize=(6, 4))
plt.pie(sales, labels=categories, autopct='%1.1f%%', colors=sns.color_palette('pastel'))
plt.title('Pie Chart: Market Share Distribution', fontweight='bold')
save_plot('viz_piechart')

# 5.3.1 Heatmap Example
plt.figure(figsize=(8, 6))
corr_matrix = np.array([
    [1.0, 0.8, -0.2, 0.1],
    [0.8, 1.0, -0.3, 0.2],
    [-0.2, -0.3, 1.0, 0.9],
    [0.1, 0.2, 0.9, 1.0]
])
sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', xticklabels=['GPA', 'Study Hours', 'Sleep', 'Stress'], yticklabels=['GPA', 'Study Hours', 'Sleep', 'Stress'])
plt.title('Correlation Heatmap', fontweight='bold')
save_plot('viz_heatmap')

print("Extra plots generated successfully in assets/ folder.")
