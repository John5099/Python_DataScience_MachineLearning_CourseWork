# Introduction to Python Programming

**Course:** Introduction to Python Programming  
**Platform:** Udacity  
**Course link:** https://www.udacity.com/enrollment/ud1110

## My Learning Notes

These are brief notes from the topics covered in the course, along with the main ideas to remember while practicing Python.

### 1. Why Python?
- Python is a readable, general-purpose programming language.
- It is used in automation, web development, data analysis, and many other areas.
- A Python program is commonly saved in a file ending in `.py`.

### 2. Data Types and Operators
- Common types: `int`, `float`, `str`, and `bool`.
- Use `type()` to inspect a value's type.
- Operators include arithmetic (`+`, `-`, `*`, `/`, `//`, `%`, `**`), comparison (`==`, `!=`, `<`, `>`), and logical (`and`, `or`, `not`).
- Convert between types with `int()`, `float()`, and `str()`.
- Use clear names, consistent indentation, and readable whitespace.

### 3. Data Structures
- **List:** ordered and mutable collection.
- **Tuple:** ordered and immutable collection.
- **Set:** collection of unique values.
- **Dictionary:** key-value pairs.
- Useful operations include indexing, slicing, membership checks, `len()`, `append()`, `pop()`, and dictionary `get()`.

### 4. Control Flow
- `if`, `elif`, and `else` let a program make decisions.
- `for` loops iterate over sequences; `while` loops repeat while a condition is true.
- `break` exits a loop and `continue` skips to the next iteration.
- List comprehensions provide a compact way to build lists.

### 5. Functions
- Functions package reusable logic using `def`.
- Parameters receive input; `return` sends a result back.
- Variables have scope: local variables belong to their function, while global variables are defined outside functions.
- Docstrings explain what a function does.
- `lambda` creates a small anonymous function.
- Iterators provide values one at a time; generators use `yield` to produce values lazily.

### 6. Scripting
- A script is a `.py` file that can be run with Python.
- `input()` reads user input and `print()` displays output.
- Use `if __name__ == "__main__":` as the script entry point.
- Handle expected errors with `try` / `except`.
- The Python standard library and third-party packages add reusable functionality.

### 7. Advanced Topics: Iterators and Generators
- `iter()` creates an iterator from an iterable; `next()` retrieves its next value.
- A generator function uses `yield` and produces values only when requested.
- Lazy iteration can save memory when working with large sequences.

## Practice

The companion file `python_practice.py` contains short examples for the topics above. Run it with:

```bash
python python_practice.py
```

