<img src="icon.png" width="50" align="left">

<br>
<br>

# Chapter 5: Data Quality & Preprocessing

Machine Learning models follow a very simple rule: **Garbage In, Garbage Out (GIGO)**. A complex, state-of-the-art model is useless if you feed it messy, inaccurate, or incomplete data. Preprocessing is the act of refining your raw data into "high-octane fuel" for your algorithms.

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/ch5_gigo_principle.png" width="500">
        <div class="figure-caption">Figure 1: The GIGO Principle - Your model's output is only as good as its input.</div>
    </div>
</div>

## 01. Why Preprocess Data?

In the real world, data is rarely "ready to use." It is often:
01. **Incomplete:** Missing values for key attributes (e.g., a customer survey with empty fields).
02. **Noisy:** Containing errors, typos, or outliers (e.g., an age recorded as -5 or 200).
03. **Inconsistent:** Different formats for the same thing (e.g., "M" vs "Male," "UK" vs "United Kingdom").

**Definition:** Data Preprocessing is the process of transforming raw data into a clean, consistent format suitable for building high-quality Machine Learning models.

## 02. The 4 Major Tasks of Preprocessing

```mermaid
flowchart LR
    A[Raw Data] --> B[Cleaning]
    B --> C[Integration]
    C --> D[Transformation]
    D --> E[Reduction]
    E --> F[Refined Data]
```

### 01. Data Cleaning
Filling in missing values, smoothing noise, and identifying/removing outliers.

### 02. Data Integration
Combining data from multiple files, databases, or sources into one unified view.

### 03. Data Transformation
Normalizing data (scaling) or converting it into different levels of abstraction (discretization).

### 04. Data Reduction
Reducing the size of the data (fewer rows or fewer columns) while keeping the most important patterns.

## 03. Handling Outliers

An **Outlier** is a data point that deviates significantly from the rest of the dataset. It’s like a person who is 7 feet tall in a room full of toddlers.

**Why handle them?**
Outliers can "pull" the model in the wrong direction, especially in algorithms like Linear Regression that try to minimize total error.

<div class="fig-grid grid-2">
    <div class="fig-item">
        <img src="assets/ch5_outlier_distortion.png">
        <div class="figure-caption">Figure 2: How a single outlier can ruin a trend line.</div>
    </div>
    <div class="fig-item">
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; border-left: 5px solid #ffc107;">
            <strong>Statistical Impact:</strong><br>
            • <strong>Mean:</strong> Highly sensitive (moves a lot).<br>
            • <strong>Median:</strong> Robust (barely moves).<br>
            • <strong>Std Dev:</strong> Increases significantly.
        </div>
    </div>
</div>

### How to handle Outliers:
01. **Remove:** If the outlier is an error or there are very few of them.
02. **Impute:** Replace the value with the Mean, Median, or Mode.
03. **Capping (Winsorizing):** Replace extreme values with a specific percentile (e.g., the 95th percentile).

## 04. Handling Missing Values

Missing data happens because of equipment failure, human error, or simply because the data wasn't available at the time.

**Strategies:**
01. **Delete Records:** Only do this if you have a massive dataset and very few missing values (e.g., 6 missing out of 400).
02. **Imputation (Quantitative):** Fill with Mean or Median. Use Median if the data has outliers.
03. **Imputation (Qualitative):** Fill with the **Mode** (most common category) or a new category like "Unknown."
04. **Predictive Imputation:** Use other columns to guess the missing value (e.g., guess "Weight" based on "Height" and "Age").

## 05. Data Transformation & Normalization

If one column is "Salary" (thousands) and another is "Age" (tens), the model might think Salary is "more important" just because the numbers are bigger. **Normalization** levels the playing field.

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/ch5_scaling_comparison.png">
        <div class="figure-caption">Figure 3: Comparing different scaling methods to normalize feature impact.</div>
    </div>
</div>

### 01. Min-Max Normalization
Maps data to a range between **0 and 1**.
*   **Formula:** $v' = \frac{v - min}{max - min}$

### 02. Z-Score Normalization
Standardizes data so the **Mean = 0** and **Std Dev = 1**. This is better if your data has extreme outliers.
*   **Formula:** $v' = \frac{v - \mu}{\sigma}$

## 06. Data Reduction: PCA

When you have 1,000 columns (features), your model might become slow and overfit. **Principal Component Analysis (PCA)** is a technique that combines correlated columns into a few "Principal Components."

*   **PC1:** The direction with the most "information" (variance).
*   **PC2:** The next best direction, perpendicular to PC1.

<div class="fig-grid grid-2">
    <div class="fig-item">
        <img src="assets/ch5_pca_concept.png">
        <div class="figure-caption">Figure 4: PCA finding the direction of maximum variance.</div>
    </div>
    <div class="fig-item">
        <div style="background: #e3f2fd; padding: 15px; border-radius: 8px; border-left: 5px solid #2196f3;">
            <strong>Why use PCA?</strong><br>
            01. <strong>Compression:</strong> Smaller datasets.<br>
            02. <strong>Speed:</strong> Faster training.<br>
            03. <strong>Visualization:</strong> Turn 10D data into 2D plots.
        </div>
    </div>
</div>

## 07. Recap

01. **Clean Data > Complex Models.** Always fix your data first.
02. **Outliers** distort averages and trend lines; handle them via removal or capping.
03. **Imputation** is the art of "guessing" missing values using Mean/Median/Mode.
04. **Normalization** ensures features with large numbers don't dominate the model.
05. **PCA** simplifies high-dimensional data without losing its soul.

## 08. Extra Resources

01. **Scikit-Learn Preprocessing Guide** – The technical documentation for implementation.
02. **Feature Engineering for Machine Learning** by Alice Zheng.
