# Data Analysis with Python (DA0101EN)

**Course link:** https://cognitiveclass.ai/courses/data-analysis-python

Brief theory notes following the course syllabus. Matching code is in `data_analysis_with_python.py`.

## Module 1: Importing Datasets
- **Understanding the domain and data:** Know what each column means and which one is the target (here, car `price`).
- **Python packages:** pandas and NumPy handle data, Matplotlib and Seaborn plot it, SciPy does statistics and scikit-learn builds models.
- **Import and export:** `read_csv()` loads data and `to_csv()` saves it.
- **Basic insights:** `head()`, `dtypes`, `info()` and `describe()` give a first look.

## Module 2: Cleaning and Preparing Data
- **Missing values:** Drop them with `dropna()`, or fill them with the mean, median or mode.
- **Data formatting:** Use consistent types and units, for example `astype()`.
- **Normalization:** Puts features on a comparable scale.
  - Simple scaling: `x / max`
  - Min-max: `(x - min) / (max - min)`
  - Z-score: `(x - mean) / std`
- **Binning:** Groups numbers into categories with `cut()`.
- **Indicator variables:** `get_dummies()` turns categories into 0/1 columns.

## Module 3: Summarizing the Data Frame
- **Descriptive statistics:** `describe()` and `value_counts()`.
- **Grouping:** `groupby()` and `pivot_table()` compare groups.
- **ANOVA:** Tests whether group means differ. A large F-score with a small p-value suggests they do.
- **Correlation:** Pearson's r ranges from -1 to 1 and measures linear association. The p-value indicates its statistical significance. Correlation does not imply causation.

## Module 4: Model Development
- **Simple linear regression:** `y = b0 + b1*x`
- **Multiple linear regression:** `y = b0 + b1*x1 + ... + bn*xn`
- **Visual evaluation:** A good linear fit has residuals scattered randomly around zero.
- **Polynomial regression and pipelines:** Powers of `x` capture curves. A pipeline chains scaling, transformation and modeling.
- **R-squared and MSE:** Higher R-squared and lower MSE mean a closer fit.
- **Prediction and decisions:** Check that predictions are realistic before acting on them.

## Module 5: Model Evaluation
- **Train/test split and cross-validation:** Measure performance on unseen data.
- **Underfitting:** The model is too simple to capture the pattern.
- **Overfitting:** The model learns noise, so it does well on training data and poorly on new data.
- **Ridge regression:** Shrinks coefficients to reduce overfitting. `alpha` sets the strength.
- **Grid search:** `GridSearchCV` tries parameter values and picks the best by cross-validation.

## How to Run
```bash
pip install numpy pandas scipy scikit-learn matplotlib
python data_analysis_with_python.py
```
