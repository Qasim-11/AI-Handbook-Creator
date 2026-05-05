import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

# Create assets directory if it doesn't exist
if not os.path.exists('assets'):
    os.makedirs('assets')

sns.set_theme(style="whitegrid")

def save_plot(name):
    plt.tight_layout()
    plt.savefig(f'assets/{name}.png', dpi=300, bbox_inches='tight')
    plt.close()

# 1. Polynomial Overfitting (Slide 7)
def plot_polynomial_fit():
    np.random.seed(42)
    x = np.sort(np.random.uniform(0, 20, 21))
    y = 0.5 * x**2 - 5 * x + 10 + np.random.normal(0, 5, 21)
    
    x_test = np.linspace(0, 20, 100).reshape(-1, 1)
    
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    degrees = [2, 8, 20]
    titles = ['Degree 2 (Good Fit)', 'Degree 8 (Overfitting?)', 'Degree 20 (Extreme Overfitting)']
    
    for i, degree in enumerate(degrees):
        poly = PolynomialFeatures(degree=degree)
        x_poly = poly.fit_transform(x.reshape(-1, 1))
        model = LinearRegression().fit(x_poly, y)
        y_pred = model.predict(poly.transform(x_test))
        
        axes[i].scatter(x, y, color='blue', label='Data Points')
        axes[i].plot(x_test, y_pred, color='red', label=f'Degree {degree}')
        axes[i].set_title(titles[i], fontweight='bold')
        axes[i].set_ylim(-15, 110)
        axes[i].legend()

    save_plot('ch6_polynomial_overfitting')

plot_polynomial_fit()

# 2. Scaling Methods Comparison (Slide 10-15)
def plot_scaling_comparison():
    np.random.seed(42)
    # Data with outliers
    data = np.concatenate([np.random.normal(50, 10, 90), [200, 250, -50]])
    
    df = pd.DataFrame({'Original': data})
    
    # Min-Max
    df['Min-Max'] = (df['Original'] - df['Original'].min()) / (df['Original'].max() - df['Original'].min())
    
    # Standardization (Z-score)
    df['Standardization'] = (df['Original'] - df['Original'].mean()) / df['Original'].std()
    
    # Robust Scaling
    q1 = df['Original'].quantile(0.25)
    q3 = df['Original'].quantile(0.75)
    iqr = q3 - q1
    df['Robust'] = (df['Original'] - df['Original'].median()) / iqr
    
    fig, axes = plt.subplots(1, 4, figsize=(18, 4))
    cols = ['Original', 'Min-Max', 'Standardization', 'Robust']
    colors = ['gray', 'skyblue', 'salmon', 'lightgreen']
    
    for i, col in enumerate(cols):
        sns.histplot(df[col], ax=axes[i], color=colors[i], kde=True)
        axes[i].set_title(f'{col} Scaling', fontweight='bold')
        
    save_plot('ch6_scaling_comparison')

plot_scaling_comparison()

# 3. Feature Transformation: Log Transformation (Slide 34)
def plot_log_transformation():
    np.random.seed(42)
    # Right-skewed data
    data = np.random.exponential(scale=2, size=1000)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    sns.histplot(data, ax=ax1, color='teal', kde=True)
    ax1.set_title('Original Skewed Data', fontweight='bold')
    
    sns.histplot(np.log1p(data), ax=ax2, color='coral', kde=True)
    ax2.set_title('Log Transformed (More Normal)', fontweight='bold')
    
    save_plot('ch6_feature_transformation')

plot_log_transformation()

# 4. Encoding Visual (Intuitive for One-Hot)
def plot_encoding_concept():
    # This is more of a diagrammatic representation
    fig, ax = plt.subplots(figsize=(8, 4))
    
    ax.text(0.5, 0.9, 'Categorical: [Red, Green, Blue]', fontsize=14, fontweight='bold', ha='center')
    
    # Label Encoding Box
    ax.text(0.25, 0.65, 'Label Encoding:', fontsize=12, fontweight='bold', ha='center')
    ax.text(0.25, 0.45, 'Red -> 0\nGreen -> 1\nBlue -> 2', fontsize=11, ha='center', 
            bbox=dict(facecolor='#f8f9fa', edgecolor='#dee2e6', boxstyle='round,pad=1'))
    
    # One-Hot Encoding Box
    ax.text(0.75, 0.65, 'One-Hot Encoding:', fontsize=12, fontweight='bold', ha='center')
    ax.text(0.75, 0.45, 'Red -> [1, 0, 0]\nGreen -> [0, 1, 0]\nBlue -> [0, 0, 1]', fontsize=11, ha='center', 
            bbox=dict(facecolor='#f8f9fa', edgecolor='#dee2e6', boxstyle='round,pad=1'))
    
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.set_axis_off()
    plt.title('Feature Encoding: Label vs One-Hot', fontweight='bold', pad=20)
    save_plot('ch6_encoding_concept')

plot_encoding_concept()

print("Chapter 6 specific plots generated.")
