
# 1. Data types, variables, operators, and type conversion
name = "Alex"
age = 21
height = 1.72
is_learning = True

print("Hello,", name)
print("Next year:", age + 1)
print("Age as text:", str(age))
print("Integer division:", 17 // 5)
print("Remainder:", 17 % 5)
print("Type of height:", type(height))


# 2. Data structures: list, tuple, set, and dictionary
topics = ["strings", "lists", "loops"]
topics.append("functions")
print("First topic:", topics[0])
print("All topics:", topics)

coordinates = (27.7, 85.3)  # tuple: immutable
unique_numbers = {1, 2, 2, 3}  # set: unique values
student = {"name": "Alex", "score": 88}
print("Coordinates:", coordinates)
print("Unique numbers:", unique_numbers)
print("Student score:", student.get("score"))


# 3. Control flow, loops, and list comprehension
score = 82
if score >= 80:
    result = "Good work"
elif score >= 50:
    result = "Keep practicing"
else:
    result = "Review the basics"
print(result)

for topic in topics:
    print("Learning:", topic)

countdown = 3
while countdown > 0:
    print(countdown)
    countdown -= 1

squares = [number ** 2 for number in range(1, 6)]
print("Squares:", squares)


# 4. Functions, parameters, return values, scope, and docstrings
def calculate_average(numbers):
    """Return the average of a non-empty list of numbers."""
    total = sum(numbers)
    return total / len(numbers)


print("Average:", calculate_average([70, 80, 90]))

# Lambda: a short anonymous function
double = lambda value: value * 2
print("Double 6:", double(6))


# 5. Iterators and generators
topic_iterator = iter(topics)
print("Iterator value:", next(topic_iterator))


def countdown_generator(start):
    """Yield numbers from start down to 1."""
    while start > 0:
        yield start
        start -= 1


print("Generator values:", list(countdown_generator(3)))


# 6. Scripting basics: input, errors, and a main entry point
def safe_divide(a, b):
    """Divide a by b and handle division by zero."""
    try:
        return a / b
    except ZeroDivisionError:
        return "Cannot divide by zero"


def main():
    print("Safe division:", safe_divide(10, 2))
    print("Error handling:", safe_divide(10, 0))

    # Uncomment to practice interactive input:
    # user_name = input("What is your name? ")
    # print(f"Welcome, {user_name}!")


if __name__ == "__main__":
    main()
