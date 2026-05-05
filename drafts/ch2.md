<img src="icon.png" width="50" align="left">

<br>
<br>

# Chapter 2: Introduction to Machine Learning

## Why Learning Matters (Human Perspective)

Humans learn because it helps us make better decisions, adapt to new situations, improve accuracy, do tasks correctly, and gain knowledge. Think of learning as updating your internal "rulebook" so you can handle new problems faster.

## 01. Human Learning vs. Machine Learning

Humans learn through experience and feedback. Machines learn through data, models, and optimization. The structures look similar, but humans are still more flexible and adaptive.

```mermaid
flowchart LR
    A[Observe] --> B[Compare]
    B --> C[Try]
    C --> D[Make Mistakes]
    D --> E[Receive Feedback]
    E --> F[Update Memory]
    F --> G[Generalize]
```

```mermaid
flowchart LR
    A[Input Data] --> B[Model]
    B --> C[Output]
    C --> D[Loss/Error]
    D --> E[Optimization]
    E --> F[Updated Model]
```

**Failure Condition:** Many AI systems miss the flexible generalization step. If a model is trained only on email spam and you ask it to detect bank fraud, it will fail and you should return control to a human.

## 02. Alan Turing and the Turing Test

Alan Turing (1950) asked a simple question: *Can machines think?* He proposed the **Turing Test**, where a human judge chats with a person and a machine. If the judge cannot tell which is which, the machine is considered intelligent.

**What this means today:** Modern ML systems are judged less by how they are built and more by how they perform in real tasks.

## 03. What Is Machine Learning?

Machine Learning (ML) is a field of Artificial Intelligence focused on systems that **learn from data**, **improve with experience**, and **perform tasks without being explicitly programmed**.

**Definition:** A computer program learns from **Experience (E)** with respect to some **Task (T)** and **Performance measure (P)** if its performance at tasks in T (measured by P) improves with experience E.

**Example (Spam Filter)**
01. **Task (T):** Classify emails as Spam or Not Spam.
02. **Experience (E):** Previously labeled emails and user feedback.
03. **Performance (P):** Accuracy (or fewer wrongly classified emails).

## 04. Traditional Programming vs. Machine Learning

Traditional programming is like a strict checklist: you provide rules and data, and the system outputs a result. ML flips this: you provide data and outputs, and the system learns the rules.

```mermaid
flowchart LR
    A[Rules + Data] --> B[Traditional Program]
    B --> C[Output]
```

```mermaid
flowchart LR
    A[Data + Output] --> B[ML Algorithm]
    B --> C[Model/Rules]
```

## 05. How Does a Machine Learn?

A machine learns by combining a dataset, a learning algorithm, and a performance check.

```mermaid
graph LR
    A[Dataset] --> B[Learning Algorithm]
    B --> C[Trained Model]
    C --> D[Evaluation]
```

## 06. Types of Machine Learning

| Type | Description | Examples |
| :--- | :--- | :--- |
| Supervised Learning | Learn from labeled data (answers known). | Spam detection, price prediction. |
| Unsupervised Learning | Discover patterns without labels. | Clustering, customer segmentation. |
| Reinforcement Learning | Learn through rewards and penalties. | Game playing, self-driving cars. |

### 01. Supervised Learning
Supervised learning uses labeled data. Inputs are features ($X$) and outputs are labels ($Y$). Data is split into training (about 70%) and testing (about 30%).

**Types:**
01. **Regression:** Predicts continuous values (e.g., house price, GPA).
02. **Classification:** Predicts categories (e.g., spam vs. not spam).

**Quick Classification vs. Regression Check:**
01. Predict final exam score from study hours → Regression.
02. Detect spam emails → Classification.
03. Predict tomorrow’s temperature → Regression.
04. Identify tumor as benign/malignant → Classification.

### 02. Unsupervised Learning
Unsupervised learning finds hidden structure when labels are not available.

**Main Techniques:**
01. **Clustering:** Group similar items (e.g., customer segmentation).
02. **Dimensionality Reduction:** Reduce features (e.g., 100 features → 10 features).
03. **Anomaly Detection:** Find rare or abnormal patterns (e.g., fraud detection).

| Technique | Goal | Typical Use |
| :--- | :--- | :--- |
| Clustering | Group similar data | Segmentation |
| Dimensionality Reduction | Simplify data | Visualization |
| Anomaly Detection | Find rare patterns | Security/Monitoring |

### 03. Reinforcement Learning
Reinforcement Learning (RL) is about agents learning by trial and error in an environment.

**Core Building Blocks:**
01. **Agent:** The learner (e.g., game character).
02. **Environment:** The world it interacts with.
03. **State:** Current situation.
04. **Action:** What the agent chooses.
05. **Reward:** Feedback signal.
06. **Policy:** Strategy for choosing actions.

**Concrete Example (Bicycle Learning):**
01. Attempt 1: Wobble (negative reward).
02. Attempt 2: Fall (negative reward).
03. Attempt N: Ride (positive reward).

## 07. ML as Function Approximation

ML is often viewed as learning a function $y = f(x)$ that maps inputs to outputs.

$$y = f(x)$$

**Why approximation?**
01. The true function is usually unknown.
02. Real-world data is noisy and imperfect.
03. We only observe input-output examples, not the full rule.

## 08. Approximation Power and Model Choice

A model can only learn patterns it is capable of representing. If a model is too simple, it will fail to capture complex patterns.

**Key idea:** Model choice limits approximation power.

## 09. The Machine Learning Pipeline

```mermaid
graph LR
    A((Collect Data)) --> B((Prepare Data))
    B --> C((Select Features))
    C --> D((Train Model))
    D --> E((Evaluate))
    E -. Improve .-> D
```

**Step-by-step routine:**
01. **Collect Data:** Get diverse, dense, and relevant data.
02. **Prepare Data:** Clean it, handle missing values, manage outliers, and split into train/test.
03. **Train the Model:** Choose the algorithm and train on the training set.
04. **Evaluate:** Test on the held-out set for accuracy and precision.
05. **Improve:** Tune parameters, change the model, or collect more data.

## 10. Applications of Machine Learning

| Domain | Example Use |
| :--- | :--- |
| Banking & Finance | Fraud detection, prediction systems |
| Healthcare | Disease analysis |
| Insurance | Risk analysis |
| Retail | Recommendation systems |

## 11. Modern Tools for ML (Python Ecosystem)

01. **Python** – Main programming language for ML.
02. **NumPy** – Numerical computation and arrays.
03. **Pandas** – Data loading, cleaning, preprocessing.
04. **Scikit-learn** – ML algorithms and evaluation.
05. **Matplotlib & Seaborn** – Visualization and plotting.
06. **TensorFlow / PyTorch** – Deep learning and neural networks.
07. **Jupyter Notebook** – Interactive experimentation environment.

## 12. Recap

01. Why learning is needed.
02. Human vs. machine learning.
03. What machine learning is.
04. Types of ML: supervised, unsupervised, reinforcement.
05. ML as function approximation.
06. ML pipeline and tools.

## 13. Extra Resources & References

**Books:**
01. Mitchell, T. M. (1997). *Machine Learning*. McGraw-Hill.
02. Russell, S., & Norvig, P. (2021). *Artificial Intelligence: A Modern Approach* (4th ed.). Pearson.
03. Sutton, R. S., & Barto, A. G. (2018). *Reinforcement Learning: An Introduction* (2nd ed.). MIT Press.
04. Amit Kumar Das et al. (2018). *Machine Learning*. Pearson India. ISBN-10: 9353066697.

**Online Resources:**
01. Google Machine Learning Crash Course.
02. OpenAI Gym Documentation.
