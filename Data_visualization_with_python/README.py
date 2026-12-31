"""
Data Visualization with Python — Practice Code
Course: https://cognitiveclass.ai/courses/data-visualization-python
Covers the course syllabus: Matplotlib basics, basic plots, specialized plots,
advanced plots (waffle, word cloud, seaborn), and Folium maps.
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Module 1 — Introduction to Visualization Tools (Line plot)
# ---------------------------------------------------------------------------
# Dataset: Immigration to Canada (simplified sample)
years = [1980, 1985, 1990, 1995, 2000, 2005, 2010, 2013]
immigrants = [1000, 1500, 2200, 2800, 3500, 4200, 5000, 5600]

plt.figure(figsize=(8, 4))
plt.plot(years, immigrants, marker='o', color='steelblue', label='Immigrants')
plt.title('Immigration to Canada (Sample)')
plt.xlabel('Year')
plt.ylabel('Number of Immigrants')
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# Multiple lines on one plot
df_imm = pd.DataFrame({
    'Year': years,
    'India': immigrants,
    'China': [500, 800, 1200, 1600, 2100, 2600, 3000, 3400],
})
df_imm.set_index('Year').plot(kind='line', marker='o')
plt.title('Immigration by Country')
plt.ylabel('Number of Immigrants')
plt.show()

# ---------------------------------------------------------------------------
# Module 2 — Basic Visualization Tools (Area, Histogram, Bar)
# ---------------------------------------------------------------------------
# Area plot (stacked)
df_imm.set_index('Year').plot(kind='area', stacked=True, alpha=0.5)
plt.title('Stacked Area Plot — Immigration by Country')
plt.ylabel('Number of Immigrants')
plt.show()

# Histogram
np.random.seed(42)
ages = np.random.normal(loc=35, scale=10, size=1000)
plt.figure(figsize=(8, 4))
plt.hist(ages, bins=20, color='skyblue', edgecolor='black')
plt.title('Histogram of Immigrant Ages')
plt.xlabel('Age')
plt.ylabel('Frequency')
plt.show()

# Bar chart
countries = ['India', 'China', 'UK', 'Philippines', 'USA']
counts = [5600, 3400, 2200, 1800, 1200]
plt.figure(figsize=(8, 4))
plt.bar(countries, counts, color='teal')
plt.title('Immigration by Country (2013)')
plt.xlabel('Country')
plt.ylabel('Count')
plt.show()

# Horizontal bar chart
plt.figure(figsize=(8, 4))
plt.barh(countries, counts, color='coral')
plt.title('Immigration by Country (Horizontal)')
plt.xlabel('Count')
plt.show()

# ---------------------------------------------------------------------------
# Module 3 — Specialized Visualization Tools (Pie, Box, Scatter, Bubble)
# ---------------------------------------------------------------------------
# Pie chart
plt.figure(figsize=(6, 6))
plt.pie(counts, labels=countries, autopct='%1.1f%%', startangle=90,
        explode=[0.05, 0, 0, 0, 0], shadow=True)
plt.title('Share of Immigration by Country')
plt.show()

# Box plot
plt.figure(figsize=(8, 4))
plt.boxplot([ages, np.random.normal(40, 8, 1000), np.random.normal(30, 12, 1000)],
            labels=['Group A', 'Group B', 'Group C'])
plt.title('Box Plot of Ages by Group')
plt.ylabel('Age')
plt.show()

# Scatter plot
x = np.random.rand(50) * 100
y = 2 * x + np.random.normal(0, 20, 50)
plt.figure(figsize=(6, 5))
plt.scatter(x, y, color='purple', alpha=0.7)
plt.title('Scatter Plot')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()

# Bubble plot (size encodes a third variable)
sizes = np.random.rand(50) * 500
plt.figure(figsize=(6, 5))
plt.scatter(x, y, s=sizes, alpha=0.5, color='green', edgecolors='black')
plt.title('Bubble Plot')
plt.xlabel('X')
plt.ylabel('Y')
plt.show()

# ---------------------------------------------------------------------------
# Module 4 — Advanced Visualization Tools (Waffle, Word Cloud, Seaborn)
# ---------------------------------------------------------------------------
# Waffle chart (built manually with a grid of squares)
from matplotlib.patches import Rectangle

def create_waffle(percent, rows=10, cols=10):
    fig, ax = plt.subplots(figsize=(4, 4))
    total = rows * cols
    filled = int(round(percent * total))
    for i in range(total):
        row, col = divmod(i, cols)
        color = 'navy' if i < filled else 'lightgrey'
        ax.add_patch(Rectangle((col, rows - row - 1), 1, 1, facecolor=color))
    ax.set_xlim(0, cols)
    ax.set_ylim(0, rows)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title(f'Waffle Chart — {int(percent * 100)}%')
    plt.show()

create_waffle(0.72)

# Word cloud
try:
    from wordcloud import WordCloud
    text = ("data visualization python matplotlib seaborn folium charts graphs "
            "insights patterns trends storytelling communication analysis")
    wc = WordCloud(width=600, height=300, background_color='white').generate(text)
    plt.figure(figsize=(8, 4))
    plt.imshow(wc, interpolation='bilinear')
    plt.axis('off')
    plt.title('Word Cloud')
    plt.show()
except ImportError:
    print("Install wordcloud (pip install wordcloud) to run the word cloud example.")

# Seaborn regression plot
try:
    import seaborn as sns
    sns.set_theme(style='whitegrid')
    plt.figure(figsize=(6, 5))
    sns.regplot(x=x, y=y, ci=95, scatter_kws={'alpha': 0.5})
    plt.title('Seaborn Regression Plot')
    plt.show()
except ImportError:
    print("Install seaborn (pip install seaborn) to run the regression plot example.")

# ---------------------------------------------------------------------------
# Module 5 — Maps and Geospatial Data (Folium)
# ---------------------------------------------------------------------------
try:
    import folium

    # Base map with markers
    canada_map = folium.Map(location=[56.1304, -106.3468], zoom_start=4)
    cities = {
        'Toronto': [43.651070, -79.347015],
        'Vancouver': [49.282730, -123.120735],
        'Montreal': [45.501690, -73.567253],
    }
    for city, coords in cities.items():
        folium.Marker(location=coords, popup=city, tooltip=city).add_to(canada_map)
    canada_map.save('canada_markers.html')

    # Choropleth map
    world_map = folium.Map(location=[0, 0], zoom_start=2)
    folium.Choropleth(
        geo_data='https://raw.githubusercontent.com/python-visualization/folium/main/examples/data/world-countries.json',
        data=pd.DataFrame({'Country': ['United States', 'Canada', 'India'],
                           'Value': [10, 5, 8]}),
        columns=['Country', 'Value'],
        key_on='feature.properties.name',
        fill_color='YlGn',
        fill_opacity=0.7,
        legend_name='Sample Value',
    ).add_to(world_map)
    world_map.save('world_choropleth.html')
    print("Folium maps saved: canada_markers.html, world_choropleth.html")
except ImportError:
    print("Install folium (pip install folium) to run the map examples.")