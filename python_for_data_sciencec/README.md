# Python for Data Science (PY0101EN)

**Course link:** https://cognitiveclass.ai/courses/python-for-data-science

Brief theory notes following the course syllabus. Matching code is in `python_for_data_science.py`.

## Module 1: Python Basics
- **First program:** `print()` shows output. Comments start with `#`.
- **Types:** `int`, `float`, `str` and `bool`. Use `type()` to check a value and `int()`, `float()` or `str()` to convert it.
- **Expressions and variables:** An expression produces a value. A variable is a name that refers to a value. `/` gives a float and `//` rounds down.
- **String operations:** Strings are immutable sequences that support indexing, slicing and methods such as `upper()`, `replace()` and `find()`.

## Module 2: Data Structures
- **List:** Ordered and mutable, written `[ ]`.
- **Tuple:** Ordered and immutable, written `( )`.
- **Set:** Unordered collection of unique items. Supports union, intersection and difference.
- **Dictionary:** Key-value pairs, written `{key: value}`. Keys are unique.

## Module 3: Programming Fundamentals
- **Conditions and branching:** `if`, `elif` and `else` choose which code runs. Combine tests with `and`, `or` and `not`.
- **Loops:** `for` iterates over a sequence. `while` repeats as long as a condition is true.
- **Functions:** Reusable blocks defined with `def` that can take arguments and return values.
- **Objects and classes:** A class is a blueprint and an object is an instance of it. Attributes hold data and methods define behavior.

## Module 4: Working with Data
- **Reading files:** `open(path, "r")` with `with` closes the file automatically.
- **Writing files:** Mode `"w"` overwrites and `"a"` appends.
- **Loading data with Pandas:** `read_csv()` loads data into a DataFrame, a table of rows and columns.
- **Working with and saving data:** Select with `df["col"]`, `loc` and `iloc`, then save with `to_csv()`.

## Module 5: NumPy and Simple APIs
- **1D arrays:** Same-type values with fast element-wise math.
- **2D arrays:** Rows and columns, described by `shape`. `@` performs matrix multiplication.
- **Simple APIs:** An API lets one program use another's features. REST APIs work over HTTP and often return JSON.
- **API setup:** Install the client library, and add an API key if the service requires one. Keep keys out of your code.

## How to Run
```bash
pip install numpy pandas requests
python python_for_data_science.py
```
