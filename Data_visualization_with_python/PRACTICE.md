# Data Visualization with Python

**Course:** Data Visualization with Python  
**Link:** https://cognitiveclass.ai/courses/data-visualization-python  
**Offered by:** CognitiveClass (IBM)  
**Level:** Beginner  
**Estimated Effort:** 10 hours  
**Course Code:** DV0101EN

---

## Overview

Data visualization is the graphical representation of data, designed to communicate
information interactively and efficiently to clients, consumers, and stakeholders.
It summarizes findings in an easy-to-explain form, helping to identify patterns or
trends. This course teaches how to create interesting charts and graphs and customize
them to be more effective and appealing to your audience.

> "A picture is worth a thousand words." This is especially true when trying to
> explain information from the analysis of increasingly large datasets.

The main goal of this course is to teach you how to present data that at first
glance seems meaningless in a form that is meaningful to people. Several techniques
have been developed to visualize data, but in this course we will use several
Python data visualization libraries, namely **Matplotlib**, **Seaborn**, and **Folium**.

---

## Syllabus

### Module 1 — Introduction to Visualization Tools
- Introduction to Data Visualization
- Introduction to Matplotlib
- Basic plots with Matplotlib
- Dataset: Immigration to Canada
- Line plots

### Module 2 — Basic Visualization Tools
- Area plots
- Histograms
- Bar charts

### Module 3 — Specialized Visualization Tools
- Pie charts
- Box plots
- Scatter plots
- Bubble plots

### Module 4 — Advanced Visualization Tools
- Waffle charts
- Word clouds
- Seaborn and regression plots

### Module 5 — Creating Maps and Visualizing Geospatial Data
- Introduction to Folium
- Maps with markers
- Choropleth maps

---

## Prerequisites
- Python 101
- Data Analysis with Python

---

## Theory

### 1. Introduction to Data Visualization
Data visualization is the graphical representation of data. It is a key skill for data
scientists: being able to tell a compelling story that visualizes data and findings in
a way that is easy to understand and sparks interest. Learning to use software tools
to visualize data also enables you to extract information, better understand the data,
and make more effective decisions.

### 2. Matplotlib
Matplotlib is the foundational Python plotting library. The `pyplot` module provides a
MATLAB-like interface. Typical workflow:
1. Import `matplotlib.pyplot as plt`
2. Prepare data (lists, NumPy arrays, or Pandas Series/DataFrames)
3. Call a plotting function (`plot`, `bar`, `hist`, `pie`, ...)
4. Customize with labels, titles, legends, colors, and styles
5. Call `plt.show()` to render

**Line plot** — shows a trend over a continuous variable (e.g., years). Multiple lines
can be overlaid to compare series.

**Area plot** — a line plot with the area under the curve filled. Useful for showing
cumulative totals or proportions over time. In Pandas: `df.plot(kind='area', stacked=True)`.

**Histogram** — shows the frequency distribution of a continuous variable by binning
data. Reveals shape, spread, and outliers.

**Bar chart** — compares categorical values. Vertical (`bar`) or horizontal (`barh`).
Grouped and stacked variants compare multiple series across categories.

### 3. Specialized Visualizations
**Pie chart** — shows proportions of a whole. Best for a small number of categories;
can be customized with `explode`, `autopct`, `startangle`, and `shadow`.

**Box plot** — summarizes a distribution via the five-number summary (min, Q1, median,
Q3, max) and flags outliers. Great for comparing distributions across groups.

**Scatter plot** — plots two continuous variables to reveal correlation and clustering.

**Bubble plot** — a scatter plot where marker size encodes a third variable.

### 4. Advanced Visualizations
**Waffle chart** — a grid of squares where filled squares represent a percentage. Good
for showing progress toward a goal. Often built with a Matplotlib `matplotlib.patches`
grid or the `pywaffle` library.

**Word cloud** — visualizes word frequency in text; larger words appear more often.
Built with the `wordcloud` library.

**Seaborn** — a statistical plotting library built on Matplotlib. Provides high-level
interfaces for attractive, informative statistical graphics, including `regplot` for
regression plots (scatter + fitted line + confidence interval).

### 5. Maps and Geospatial Data (Folium)
Folium builds interactive Leaflet maps. Core concepts:
- `folium.Map(location=[lat, lon], zoom_start=n)` creates a base map
- `folium.Marker` adds point markers with popups/tooltips
- `folium.Choropleth` shades geographic regions according to a data column — ideal for
  visualizing regional statistics

---

## Files
- `data_visualization_practice.py` — brief practiced code covering the course syllabus.