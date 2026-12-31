# Pandas

**Course:** Pandas  
**Link:** https://www.kaggle.com/learn/pandas  
**Offered by:** Kaggle Learn  
**Instructor:** Aleksey Bilogur  
**Level:** Beginner  
**Format:** Self-paced, hands-on coding exercises

---

## Overview

Pandas is Python's powerful data analysis and manipulation library. This course teaches you how to create, read, and write DataFrames; index and select data; apply summary functions and maps; group and sort data; handle data types and missing values; and rename and combine datasets. Each lesson combines a tutorial with hands-on exercises using real-world datasets (wine reviews).

---

## Syllabus

### Lesson 1 — Creating, Reading and Writing
- Creating `DataFrame` and `Series` objects
- Reading CSV files with `pd.read_csv()`
- Writing to CSV with `.to_csv()`
- Inspecting data with `.head()`, `.shape`, `.info()`

### Lesson 2 — Indexing, Selecting and Assigning
- Column selection: `df['col']`, `df[['col1', 'col2']]`
- Label-based selection with `.loc[]`
- Position-based selection with `.iloc[]`
- Boolean indexing and filtering
- Assigning values to subsets

### Lesson 3 — Summary Functions and Maps
- Descriptive statistics: `.describe()`, `.mean()`, `.median()`
- Unique values and counts: `.unique()`, `.value_counts()`
- Mapping and applying functions: `.map()`, `.apply()`

### Lesson 4 — Grouping and Sorting
- Grouping with `.groupby()`
- Aggregating with `.agg()`
- Sorting with `.sort_values()`
- MultiIndex and grouping multiple columns

### Lesson 5 — Data Types and Missing Values
- Checking data types with `.dtypes`
- Converting types with `.astype()`
- Detecting missing values: `.isnull()`, `.notnull()`
- Handling missing values: `.fillna()`, `.dropna()`

### Lesson 6 — Renaming and Combining
- Renaming columns and indexes: `.rename()`, `.rename_axis()`
- Concatenating DataFrames: `pd.concat()`
- Joining DataFrames: `.join()`, `pd.merge()`

---

## Theory

### 1. Creating, Reading and Writing Data
Pandas provides two core data structures: **Series** (one-dimensional labeled array) and **DataFrame** (two-dimensional table with labeled columns). DataFrames can be created from dictionaries, lists of dictionaries, or NumPy arrays. CSV files are loaded with `pd.read_csv()` and saved with `.to_csv()`. Initial inspection uses `.head()`, `.shape`, `.info()`, and `.describe()` to understand structure, types, and summary statistics [citation:3][citation:6].

### 2. Indexing, Selecting and Assigning
Data selection uses two primary accessors: `.loc[]` selects by **label** (index name or column name), while `.iloc[]` selects by **integer position**. A single column returns a Series; a list of columns returns a DataFrame. Boolean masks filter rows: `df[df['col'] > value]`. Multiple conditions use `&` (and) and `|` (or) with parentheses. Values can be assigned to filtered subsets using `.loc[]` [citation:3][citation:8].

### 3. Summary Functions and Maps
Summary functions extract insights: `.describe()` gives count, mean, std, min, quartiles, and max; `.mean()` and `.median()` compute central tendency; `.value_counts()` counts unique values; `.unique()` returns distinct values. `.map()` transforms a Series element-wise; `.apply()` applies a function along an axis of a DataFrame [citation:3][citation:12].

### 4. Grouping and Sorting
`.groupby()` splits data into groups based on one or more columns, then aggregation functions (`.mean()`, `.sum()`, `.count()`) compute statistics per group. `.agg()` allows multiple named aggregations at once. `.sort_values()` orders rows by column values (ascending or descending). Grouping creates a MultiIndex when multiple columns are used [citation:3][citation:8].

### 5. Data Types and Missing Values
Every column has a dtype (`int64`, `float64`, `object`, etc.). `.astype()` converts types. Missing values are represented as `NaN` (for numeric) or `None` (for object). `.isnull()` returns a boolean mask; `.isnull().sum()` counts missing values per column. `.fillna(value)` replaces missing values; `.dropna()` removes rows or columns containing missing values [citation:3][citation:11].

### 6. Renaming and Combining
`.rename(columns={'old': 'new'})` renames columns; `.rename_axis()` renames the index. `pd.concat([df1, df2])` stacks DataFrames vertically (axis=0) or horizontally (axis=1). `.join()` combines on index; `pd.merge()` combines on specified columns with SQL-like join types (`inner`, `left`, `right`, `outer`) [citation:3][citation:12].

---

## Files
- `pandas_practice.py` — Brief practiced code covering the six course lessons.