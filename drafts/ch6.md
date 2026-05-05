<img src="icon.png" width="50" align="left">

<br>
<br>

# Chapter 6: Feature Engineering

Raw data is like crude oil—it has immense potential, but it isn't very useful until it's refined. **Feature Engineering** is the "refinery" of the Machine Learning pipeline. It is the process of transforming raw inputs into meaningful features that allow models to learn more effectively.

```mermaid
flowchart TB
    A["Categorical Encoding"] --> B[Label Encoding]
    A --> C[One-Hot Encoding]

    B --> B1["Red -> 0"]
    B --> B2["Green -> 1"]
    B --> B3["Blue -> 2"]

    C --> C1["Red -> [1, 0, 0]"]
    C --> C2["Green -> [0, 1, 0]"]
    C --> C3["Blue -> [0, 0, 1]"]
```

<div class="figure-caption">Figure 1: Translating raw data into a language machines can understand.</div>

## 01. What is Feature Engineering?

**Definition:** Feature Engineering is the act of extracting features from raw data and transforming them into formats that are suitable for machine learning models.

In the slides, we saw that the right features can "ease the difficulty of modeling." Think of it this way: if you're trying to predict if a house will sell, the raw data might be "GPS Coordinates." But a better feature would be "Distance to the nearest school." Both represent the same thing (location), but the latter is much easier for a model to use.

## 02. Feature Scaling

If one feature has a range of 0 to 1,000,000 (like Salary) and another has a range of 0 to 10 (like Years of Experience), the model might think Salary is "more important" simply because the numbers are larger. **Scaling** levels the playing field.

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/ch6_scaling_comparison.png">
        <div class="figure-caption">Figure 2: Comparison of different scaling techniques on data with outliers.</div>
    </div>
</div>

### The Top 5 Scaling Methods:

01. **Absolute Maximum Scaling:** Divides every value by the maximum absolute value in the column. Maps data to [-1, 1].
    *   **Formula:** $x_{new} = \frac{x}{|max(x)|}$
02. **Min-Max Scaling:** Maps data to a specific range (usually 0 to 1). Highly sensitive to outliers.
    *   **Formula:** $x_{new} = \frac{x - x_{min}}{x_{max} - x_{min}}$
03. **Normalization (Mean Scaling):** Similar to Min-Max but uses the average instead of the minimum.
    *   **Formula:** $x_{new} = \frac{x - x_{mean}}{x_{max} - x_{min}}$
04. **Standardization (Z-Score):** Centers data around a mean of 0 with a standard deviation of 1. Best for Gaussian (bell-shaped) data.
    *   **Formula:** $x_{new} = \frac{x - \mu}{\sigma}$
05. **Robust Scaling:** Uses the Median and Interquartile Range (IQR). It is "robust" because it isn't ruined by outliers.
    *   **Formula:** $x_{new} = \frac{x - x_{median}}{Q3 - Q1}$

## 03. Feature Discretization (Binning)

Sometimes, a continuous number is too precise. Is there really a difference between a customer who is 25.4 years old and 25.5? Probably not. **Discretization** groups these numbers into "bins."

**Definition:** Discretization is the process of transforming continuous variables into discrete ones by creating intervals (bins).

| Method | Definition | Example |
| :--- | :--- | :--- |
| **Equal Width** | Divides the range into N bins of the same size. | Age 0-20, 20-40, 40-60. |
| **Equal Frequency** | Divides data so each bin has the same number of points. | Top 25%, Middle 50%, Bottom 25%. |

## 04. Feature Encoding

Computers only speak "Numbers." If your data has "Red," "Green," and "Blue," you must encode them.

### 01. One-Hot Encoding
Creates a new column for every category. Each column contains a 1 or a 0.
*   **Best for:** Nominal data (no order, like car brands).
*   **Pro:** No fake relationships (Red is not "less than" Blue).
*   **Con:** Can create too many columns (High Dimensionality).

### 02. Label Encoding
Assigns a number to each category (Red=0, Green=1).
*   **Warning:** Models might think Green (1) is "better" than Red (0) just because the number is higher. Use with caution!

### 03. Target Encoding
Replaces the category with the average value of the target variable for that category.
*   **Example:** If "Audi" cars usually sell for $50k, replace "Audi" with 50,000.

## 05. Feature Transformation

Sometimes data is "skewed" (all bunched up on one side). Transformation helps spread it out to look more like a normal distribution, which many models prefer.

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/ch6_feature_transformation.png">
        <div class="figure-caption">Figure 3: Using Log Transformation to handle skewed data.</div>
    </div>
</div>

**Common Transformations:**
*   **Logarithmic:** $log(x+1)$. Good for data that grows exponentially.
*   **Square Root:** $\sqrt{x}$. Helps compress large values.
*   **Box-Cox:** A powerful family of transformations for positive data.

## 06. Polynomial Features & Overfitting

If a straight line doesn't fit your data, you can create **Polynomial Features** (e.g., $x^2, x^3$).

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/ch6_polynomial_overfitting.png">
        <div class="figure-caption">Figure 4: The danger of increasing polynomial degrees - Overfitting.</div>
    </div>
</div>

**The Overfitting Problem:**
If you use a degree that is too high (like Degree 20 in Figure 4), the model will pass through every single data point perfectly, but it will fail miserably on new, unseen data because it is too "wiggly."

## 07. Feature Extraction

Feature Extraction is about creating entirely new features from messy, raw sources.

01. **Text:** Using "Bag-of-Words" or "TF-IDF" to turn sentences into vectors.
02. **Images:** Using "Pixels" or "CNN Embeddings" to represent visuals.
03. **Audio:** Using "MFCC" to represent sound frequencies.
04. **Tabular:** "Feature Crossing" (combining two columns, like `Height * Width = Area`).

## 08. Feature Selection

You don't always need every feature. In fact, "too much info" can confuse the model (Overfitting).

```mermaid
flowchart LR
    A[All Features] --> B{Selector}
    B --> C[Subset of Features]
    C --> D[Model Training]
```

### Methods of Selection:
01. **Filter Method:** Quickly checks features using math (like Correlation) before training the model. Fast but less accurate.
02. **Wrapper Method:** Trains the model multiple times with different combinations to find the best set.
    *   **Forward Selection:** Starts with 0 features and adds the best one by one.
    *   **Backward Selection:** Starts with all features and removes the worst one by one.

## 09. The Iterative Workflow

Feature engineering isn't a "one and done" task. It is a loop:

01. **Brainstorm:** Think about what might matter (Domain Knowledge).
02. **Devise:** Create the features (Extraction/Transformation).
03. **Select:** Pick the most important ones.
04. **Evaluate:** Test the model. If it's not good enough, go back to step 1!

```mermaid
flowchart TD
    A[Brainstorm] --> B[Devise]
    B --> C[Select]
    C --> D[Evaluate]
    D -->|Not good enough| A
    D -->|Success| E[Final Model]
```
