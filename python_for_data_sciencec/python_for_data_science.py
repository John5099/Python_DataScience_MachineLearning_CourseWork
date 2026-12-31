"""Practice code for Python for Data Science (PY0101EN).
https://cognitiveclass.ai/courses/python-for-data-science
"""
import numpy as np
import pandas as pd
import requests

# ---------- Module 1: Python Basics ----------
print("Hello, Python!")

# Types
print(type(11), type(2.5), type("data"), type(True))
print(int("7") + float("2.5"))

# Expressions and variables
minutes = 142
print(minutes / 60, minutes // 60, minutes % 60)

# String operations
text = "Data Science"
print(text[0], text[0:4], text.upper(), text.replace("Data", "Computer"), text.find("Sci"))

# ---------- Module 2: Data Structures ----------
# Lists and tuples
scores = [80, 95, 70]
scores.append(88)
print(sorted(scores))
point = (3, 4)
x, y = point
print(x, y)

# Sets
a, b = {"python", "sql", "r"}, {"python", "java"}
print(a & b, a | b, a - b)

# Dictionaries
student = {"name": "Asha", "age": 21}
student["course"] = "PY0101EN"
print(student.keys(), student.values())

# ---------- Module 3: Programming Fundamentals ----------
# Conditions and branching
age = student["age"]
if age < 13:
    print("child")
elif age < 20:
    print("teen")
else:
    print("adult")

# Loops
for i, score in enumerate(scores):
    print(i, score)

count = 3
while count > 0:
    print("countdown:", count)
    count -= 1


# Functions
def average(numbers):
    """Return the mean of a non-empty list."""
    return sum(numbers) / len(numbers)


print("average:", average(scores))


# Objects and classes
class Circle:
    def __init__(self, radius=1):
        self.radius = radius

    def area(self):
        return 3.14159 * self.radius ** 2


print("area:", Circle(3).area())

# ---------- Module 4: Working with Data ----------
# Writing files
with open("students.csv", "w") as f:
    f.write("name,score\nAsha,88\nBikash,92\n")
    f.write("Chitra,75\n")

# Reading files
with open("students.csv", "r") as f:
    print(f.read())

# Pandas: load, work with and save data
df = pd.read_csv("students.csv")
print(df.head())
print(df.loc[0, "name"], df.iloc[1, 1])
passed = df[df["score"] > 80]
passed.to_csv("passed_students.csv", index=False)
print(passed)

# ---------- Module 5: NumPy and Simple APIs ----------
# 1D arrays
u = np.array([1, 2, 3])
v = np.array([4, 5, 6])
print(u + v, u * 2, np.dot(u, v), u.mean())

# 2D arrays
m = np.array([[1, 2], [3, 4]])
print(m.shape, m[1, 0])
print(m @ m)

# Simple REST API call (needs internet; no API key required)
try:
    response = requests.get("https://api.github.com/repos/python/cpython", timeout=10)
    response.raise_for_status()
    print("CPython stars:", response.json()["stargazers_count"])
except requests.RequestException as error:
    print("API request failed:", error)
