<img src="icon.png" width="50" align="left">

<br>
<br>

# Chapter 4: Data Understanding and Exploration

Before feeding data into a Machine Learning model, you must first understand it. Imagine trying to cook a meal without knowing what ingredients you have in the pantry. Data understanding and exploration is the process of inspecting your ingredients to ensure they are high quality, relevant, and properly prepared.

## 01. What Is Data Understanding?

**Definition:** Data Understanding is the initial phase in data science where data is collected, described, and explored to assess its quality, structure, and relevance to the problem.

It is crucial because it helps in:
01. Cleaning unwanted or messy data.
02. Selecting the right ML models.
03. Avoiding biases in the final predictions.

## 02. Data Exploration

Data Exploration goes a step further. It is the process of examining and summarizing datasets using statistical measures and visualizations.

**Why should we explore data?**
01. **Detect anomalies:** Find outliers or weird values (e.g., an age of 150 years).
02. **Understand structure:** Know what your data looks like.
03. **Generate hypotheses:** Form initial ideas before formal analysis.
04. **Check assumptions:** Ensure the data meets the requirements for specific statistical methods.

**Pros vs. Cons of Data Exploration:**

| Aspect | Pros | Cons |
| :--- | :--- | :--- |
| **Time** | Identifies issues early. | Can be very time-consuming. |
| **Insights** | Uncovers hidden patterns. | Highly subjective interpretation. |
| **Accuracy** | Improves final model performance. | Risk of over-exploration (getting lost in the data). |

## 03. What Is Data?

Data refers to raw facts, figures, or symbols that represent observations. A **dataset** is a collection of related information.

**Key Terms:**
01. **Record (Row):** A single entry representing one instance (e.g., one student).
02. **Attribute (Column/Feature):** A variable, dimension, or field (e.g., Age, Major, GPA).

## 04. Data Types

Data types classify variables based on their nature. This determines how we can visualize them and what statistical methods we can apply.

```mermaid
flowchart TD
    A[Data] --> B[Qualitative / Categorical]
    A --> C[Quantitative / Numeric]
    B --> D[Nominal]
    B --> E[Ordinal]
    C --> F[Interval]
    C --> G[Ratio]
```

### 01. Qualitative Data (Categorical)
Represents groups or categories without numerical value. Focuses on classification.
*   **Nominal Data:** Categories with **no natural order** (e.g., Gender, Blood Type, Colors).
*   **Ordinal Data:** Categories with a **natural order/ranking**, but the differences between ranks may not be equal (e.g., Education Level, Customer Satisfaction: Poor/Good/Excellent).

### 02. Quantitative Data (Numeric)
Consists of values that can be counted or measured, allowing for math operations.
*   **Interval Data:** Numeric data with meaningful differences, but **no true zero** (e.g., Temperature in Celsius, IQ scores). You can add/subtract, but saying "twice as hot" doesn't make sense.
*   **Ratio Data:** Numeric data with meaningful differences and a **true zero** (e.g., Weight, Height, Age, Distance). You can perform all math operations, including multiplication/division.

## 05. Visualization and Plotting

**Definition:** Visualization is the graphical representation of data to uncover insights.

Human brains process visuals much faster than raw text or tables. Visualizations make it easier to spot trends, detect outliers, and communicate findings.

### 01. Plots for Numerical Data

<div class="fig-grid grid-2">
    <div class="fig-item">
        <img src="assets/viz_boxplot.png">
        <div class="figure-caption">Box Plot: Shows median and outliers.</div>
    </div>
    <div class="fig-item">
        <img src="assets/viz_scatterplot.png">
        <div class="figure-caption">Scatter Plot: Visualizes relationships.</div>
    </div>
</div>

### 02. Plots for Categorical Data

<div class="fig-grid grid-2">
    <div class="fig-item">
        <img src="assets/viz_barchart.png">
        <div class="figure-caption">Bar Chart: Compares frequencies.</div>
    </div>
    <div class="fig-item">
        <img src="assets/viz_piechart.png">
        <div class="figure-caption">Pie Chart: Shows proportions.</div>
    </div>
</div>

### 03. Advanced Plots

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/viz_heatmap.png" width="400">
        <div class="figure-caption">Heatmap: Visualizes correlation matrices and density.</div>
    </div>
</div>

## 06. Exploring Data Distributions

ML algorithms often make assumptions about how data is distributed. Knowing your distribution impacts model performance and guides preprocessing.

### 01. Core Distributions

<div class="fig-grid grid-2x2">
    <div class="fig-item">
        <img src="assets/dist_normal.png">
        <div class="figure-caption">Normal: The classic Bell Curve.</div>
    </div>
    <div class="fig-item">
        <img src="assets/dist_uniform.png">
        <div class="figure-caption">Uniform: Equal probability.</div>
    </div>
    <div class="fig-item">
        <img src="assets/dist_right_skewed.png">
        <div class="figure-caption">Right-Skewed: Long tail on the right.</div>
    </div>
    <div class="fig-item">
        <img src="assets/dist_left_skewed.png">
        <div class="figure-caption">Left-Skewed: Long tail on the left.</div>
    </div>
</div>

### 02. Advanced Distributions

<div class="fig-grid grid-3-tri">
    <div class="fig-item">
        <img src="assets/dist_binomial.png">
        <div class="figure-caption">Binomial: Success/Failure counts.</div>
    </div>
    <div class="fig-item">
        <img src="assets/dist_poisson.png">
        <div class="figure-caption">Poisson: Events in a fixed interval.</div>
    </div>
    <div class="fig-item">
        <img src="assets/dist_multimodal.png">
        <div class="figure-caption">Multimodal: Multiple distinct peaks.</div>
    </div>
</div>

<div class="fig-grid">
    <div class="fig-item">
        <img src="assets/dist_exponential.png" width="400">
        <div class="figure-caption">Exponential Distribution: Often models time-to-failure or wait times.</div>
    </div>
</div>

## 07. Recap

01. Data exploration is essential for cleaning data and finding hidden patterns.
02. Know your data types: Nominal, Ordinal, Interval, and Ratio.
03. Use the right plot: Histograms/Box plots for distribution, Scatter plots for relationships, Bar charts for categories.
04. Understand distributions (Normal, Skewed, etc.) because they dictate which ML models will work best.

## 08. Extra Resources

01. **Exploratory Data Analysis** by John W. Tukey.
02. **Pandas, Matplotlib, and Seaborn** - Essential Python libraries for data manipulation and visualization.
