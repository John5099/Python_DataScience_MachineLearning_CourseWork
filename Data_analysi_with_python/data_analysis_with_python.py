"""Practice code for Data Analysis with Python (DA0101EN).
https://cognitiveclass.ai/courses/data-analysis-python

Uses a small made-up car dataset so it runs offline.
"""
import matplotlib
matplotlib.use("Agg")  # save plots to file without opening a window
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats
from sklearn.linear_model import LinearRegression, Ridge
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.model_selection import GridSearchCV, cross_val_score, train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import PolynomialFeatures, StandardScaler

# ---------- Module 1: Importing Datasets ----------
rng = np.random.default_rng(42)
n = 120
hp = rng.integers(60, 220, n).astype(float)
weight = 1500 + 7 * hp + rng.normal(0, 150, n)
drive = rng.choice(["fwd", "rwd", "4wd"], n)
price = 2000 + 90 * hp + 2 * weight + 1500 * (drive == "rwd") + rng.normal(0, 1500, n)

raw = pd.DataFrame({"horsepower": hp, "weight": weight.round(), "drive": drive, "price": price.round()})
raw.loc[[3, 17, 45], "horsepower"] = np.nan  # add missing values to practise on
raw.to_csv("cars.csv", index=False)

df = pd.read_csv("cars.csv")
print(df.head())
print(df.dtypes)
print(df.describe(include="all"))

# ---------- Module 2: Cleaning and Preparing ----------
print(df.isnull().sum())
df["horsepower"] = df["horsepower"].fillna(df["horsepower"].mean())
df["price"] = df["price"].astype(int)

# Normalization: simple scaling, min-max, z-score
w = df["weight"]
df["weight_simple"] = w / w.max()
df["weight_minmax"] = (w - w.min()) / (w.max() - w.min())
df["weight_z"] = (w - w.mean()) / w.std()

# Binning and indicator variables
df["power_level"] = pd.cut(df["horsepower"], bins=3, labels=["low", "medium", "high"])
df = pd.concat([df, pd.get_dummies(df["drive"], prefix="drive", dtype=int)], axis=1)
print(df.head())

# ---------- Module 3: Summarizing ----------
print(df["drive"].value_counts())
print(df.groupby("drive")["price"].mean())
print(df.pivot_table(values="price", index="drive", columns="power_level", aggfunc="mean", observed=False))

# ANOVA
groups = [g["price"] for _, g in df.groupby("drive")]
f_score, p_value = stats.f_oneway(*groups)
print(f"ANOVA: F={f_score:.2f}, p={p_value:.4f}")

# Correlation
print(df[["horsepower", "weight", "price"]].corr())
r, p = stats.pearsonr(df["horsepower"], df["price"])
print(f"Pearson r={r:.3f}, p={p:.2e}")

# ---------- Module 4: Model Development ----------
y = df["price"]


def report(name, model, X):
    model.fit(X, y)
    pred = model.predict(X)
    print(f"{name}: R2={r2_score(y, pred):.3f}, MSE={mean_squared_error(y, pred):,.0f}")
    return pred


features = ["horsepower", "weight", "drive_rwd"]
simple = LinearRegression()
simple_pred = report("Simple", simple, df[["horsepower"]])
report("Multiple", LinearRegression(), df[features])

pipe = Pipeline([
    ("scale", StandardScaler()),
    ("poly", PolynomialFeatures(degree=2, include_bias=False)),
    ("model", LinearRegression()),
])
report("Polynomial pipeline", pipe, df[features])

# Visual evaluation: regression line and residuals
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 4))
ax1.scatter(df["horsepower"], y)
order = np.argsort(df["horsepower"].to_numpy())
ax1.plot(df["horsepower"].to_numpy()[order], simple_pred[order], color="red")
ax1.set(title="Regression fit", xlabel="horsepower", ylabel="price")
ax2.scatter(df["horsepower"], y - simple_pred)
ax2.axhline(0, color="red")
ax2.set(title="Residuals", xlabel="horsepower", ylabel="error")
fig.tight_layout()
fig.savefig("model_plots.png")

# Prediction
new_car = pd.DataFrame({"horsepower": [130]})
print("Predicted price at 130 hp:", round(simple.predict(new_car)[0]))

# ---------- Module 5: Model Evaluation ----------
X_train, X_test, y_train, y_test = train_test_split(df[features], y, test_size=0.3, random_state=1)

scores = cross_val_score(LinearRegression(), X_train, y_train, cv=4)
print("Cross-validation R2:", scores.mean().round(3))

# Underfitting vs overfitting: compare train and test scores by degree
for degree in [1, 2, 6]:
    model = Pipeline([
        ("scale", StandardScaler()),
        ("poly", PolynomialFeatures(degree=degree)),
        ("model", LinearRegression()),
    ]).fit(X_train, y_train)
    print(f"degree {degree}: train={model.score(X_train, y_train):.3f}, test={model.score(X_test, y_test):.3f}")

# Ridge regression with grid search
ridge = Pipeline([("scale", StandardScaler()), ("model", Ridge())])
grid = GridSearchCV(ridge, {"model__alpha": [0.01, 0.1, 1, 10, 100]}, cv=4)
grid.fit(X_train, y_train)
print("Best alpha:", grid.best_params_["model__alpha"])
print("Test R2:", round(grid.score(X_test, y_test), 3))
