"""
Pandas — Kaggle Learn Practice Code
Course: https://www.kaggle.com/learn/pandas
Covers: Creating/Reading/Writing, Indexing/Selecting/Assigning,
Summary Functions/Maps, Grouping/Sorting, Data Types/Missing Values,
Renaming/Combining.
"""

import pandas as pd
import numpy as np

# ===========================================================================
# Lesson 1 — Creating, Reading and Writing
# ===========================================================================
# Create a DataFrame from a dictionary
df = pd.DataFrame({
    'country': ['Italy', 'France', 'Spain', 'Germany', 'Portugal'],
    'points': [87, 85, 90, 88, 86],
    'price': [25.0, 30.0, 20.0, 28.0, 22.0],
    'province': ['Tuscany', 'Bordeaux', 'Rioja', 'Mosel', 'Douro']
})

# Inspect
print("Shape:", df.shape)
print("Head:\n", df.head())
print("Info:")
df.info()

# Read/write (commented — requires a CSV file)
# df = pd.read_csv('winemag-data-130k-v2.csv')
# df.to_csv('output.csv', index=False)

# Create a Series
s = pd.Series([1, 2, 3], index=['a', 'b', 'c'], name='values')
print("\nSeries:\n", s)

# ===========================================================================
# Lesson 2 — Indexing, Selecting and Assigning
# ===========================================================================
# Column selection
print("\nCountry column:\n", df['country'])
print("\nCountry + points:\n", df[['country', 'points']])

# loc (label-based)
print("\nRow 0 via loc:\n", df.loc[0])
print("\nRow 0, country via loc:", df.loc[0, 'country'])

# iloc (position-based)
print("\nRow 0 via iloc:\n", df.iloc[0])
print("\nFirst 2 rows, first 2 cols:\n", df.iloc[:2, :2])

# Boolean filtering
high_points = df[df['points'] > 86]
print("\nPoints > 86:\n", high_points)

# Multiple conditions
filtered = df[(df['points'] > 85) & (df['price'] < 28)]
print("\nPoints > 85 AND price < 28:\n", filtered)

# isin
selected = df[df['country'].isin(['Italy', 'Spain'])]
print("\nItaly or Spain:\n", selected)

# Assigning values
df.loc[df['points'] > 89, 'points'] = 95
print("\nAfter assigning 95 to points > 89:\n", df)

# ===========================================================================
# Lesson 3 — Summary Functions and Maps
# ===========================================================================
print("\nDescribe:\n", df.describe())
print("\nMean points:", df['points'].mean())
print("\nMedian price:", df['price'].median())
print("\nUnique countries:", df['country'].unique())
print("\nValue counts:\n", df['country'].value_counts())

# map: transform a Series
df['price_doubled'] = df['price'].map(lambda p: p * 2)
print("\nAfter map (price_doubled):\n", df[['country', 'price', 'price_doubled']])

# apply: apply a function to a DataFrame column
df['points_category'] = df['points'].apply(
    lambda p: 'high' if p >= 90 else 'medium'
)
print("\nAfter apply (points_category):\n", df[['country', 'points', 'points_category']])

# ===========================================================================
# Lesson 4 — Grouping and Sorting
# ===========================================================================
# Create a larger sample for grouping
df2 = pd.DataFrame({
    'country': ['Italy', 'Italy', 'France', 'France', 'Spain', 'Spain'],
    'points': [87, 92, 85, 88, 90, 86],
    'price': [25, 40, 30, 35, 20, 22]
})

# Groupby + mean
print("\nMean points by country:\n", df2.groupby('country')['points'].mean())

# Groupby + multiple aggregations
agg_result = df2.groupby('country').agg(
    avg_points=('points', 'mean'),
    max_price=('price', 'max'),
    count=('points', 'count')
)
print("\nAggregated:\n", agg_result)

# Sorting
print("\nSorted by points (desc):\n", df2.sort_values('points', ascending=False))

# Multiple column sort
print("\nSorted by country then points:\n",
      df2.sort_values(['country', 'points'], ascending=[True, False]))

# ===========================================================================
# Lesson 5 — Data Types and Missing Values
# ===========================================================================
df3 = pd.DataFrame({
    'country': ['Italy', 'France', None, 'Germany'],
    'points': [87, 85, 90, None],
    'price': [25.0, None, 20.0, 28.0]
})

print("\nDtypes:\n", df3.dtypes)
print("\nIsnull:\n", df3.isnull())
print("\nMissing count per column:\n", df3.isnull().sum())

# Fill missing
df_filled = df3.fillna({'country': 'Unknown', 'points': 0, 'price': 0})
print("\nAfter fillna:\n", df_filled)

# Drop missing
df_dropped = df3.dropna()
print("\nAfter dropna:\n", df_dropped)

# Type conversion
df3['points'] = df3['points'].astype('float64')
print("\nAfter astype:\n", df3.dtypes)

# ===========================================================================
# Lesson 6 — Renaming and Combining
# ===========================================================================
# Rename columns
df_renamed = df2.rename(columns={'points': 'score', 'price': 'cost'})
print("\nAfter rename:\n", df_renamed)

# Concatenate vertically
df_a = pd.DataFrame({'country': ['Italy'], 'points': [87]})
df_b = pd.DataFrame({'country': ['France'], 'points': [85]})
concat_df = pd.concat([df_a, df_b], ignore_index=True)
print("\nAfter concat:\n", concat_df)

# Merge on a key column
df_left = pd.DataFrame({
    'country': ['Italy', 'France', 'Spain'],
    'points': [87, 85, 90]
})
df_right = pd.DataFrame({
    'country': ['Italy', 'France', 'Germany'],
    'price': [25, 30, 28]
})
merged = pd.merge(df_left, df_right, on='country', how='inner')
print("\nAfter merge (inner):\n", merged)

# Join on index
df_left_idx = df_left.set_index('country')
df_right_idx = df_right.set_index('country')
joined = df_left_idx.join(df_right_idx, how='left')
print("\nAfter join (left):\n", joined)