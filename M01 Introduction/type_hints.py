#Python Type Hints 
#Why Do We Use Type Hints in Python?
#We use Type Hints to specify what type of data a variable, parameter, or function should accept or return.
"""When we create a variable in Python, do we need to tell Python whether it is a string, integer, or float?
No! Python automatically understands the data type."""
#Important Point
#Type hints do not enforce data types automatically at runtime. They provide guidance to developers and help tools like Pylance and MyPy detect potential errors.

#Note: Type Hints make Python code more readable, understandable, and maintainable.


# ==========================================
# 1. Variables Without Type Hints
# ==========================================

# Python automatically identifies the data types




name = "Muhammad Kashif Javed"  # String
age = 28                        # Integer
price = 99.5                    # Float
is_active = True                # Boolean

# Printing variable values
print("Without Type Hints:")

print(name)
print(age)
print(price)
print(is_active)

# Checking actual data types
print(type(name))
print(type(age))
print(type(price))
print(type(is_active))


# ==========================================
# 2. Variables With Type Hints
# ==========================================

# Syntax:
# variable_name: data_type = value

student_name: str = "Muhammad Kashif Javed"
student_age: int = 28
student_price: float = 99.5
student_is_active: bool = True

# Printing variable values
print("\nWith Type Hints:")

print(student_name)
print(student_age)
print(student_price)
print(student_is_active)

# Checking actual data types
print(type(student_name))
print(type(student_age))
print(type(student_price))
print(type(student_is_active))

#Type Hints in Functions

#Without Type Hints
def add(a, b):
    return a + b

result = add(10, 20)
print(result)

#Wit Type Hints
# a and b should be integers.
# The function should return -> an integer.

def sum(a: int, b: int) -> int:
    return a + b

result = sum(10, 20)
print(result)


# Function with required parameter

def root(number: int | float) -> float:
    return pow(number, 0.5)


Power = root(12)
print(Power)


# Function with optional parameter (None)

def root_optional(number: int | float | None = None) -> float | None:

    if number is None:
        return None

    return pow(number, 0.5)


Power2 = root_optional()
print(Power2)

Power3 = root_optional(25)
print(Power3)


# 1-List Type Hints
#Without Type Hints:
students = ["Ali", "Ahmed", "Kashif"]
print(students)

##Wit Type Hints:
students2: list[str] = ["Ali", "Ahmed", "Kashif"]
print(students)

# List of integers
numbers: list[int] = [10, 20, 30, 40]

# List of floats
prices: list[float] = [10.5, 20.5, 30.5]

# List of strings
names: list[str] = ["Ali", "Ahmed", "Kashif"]

# List of booleans
status: list[bool] = [True, False, True]

print(numbers)
print(prices)
print(names)
print(status)

data: list[int | str] = [10, 20, "Ali", "Ahmed"]
print(data)

# 2-Tuple Type Hints
#Tuple is an ordered collection that cannot be modified after creation.

student: tuple[str, int, float] = ("Kashif", 28, 85.5)

print(student)
print(student[0])
print(student[1])
print(student[2])

#if tuple unkown length

table: tuple[int,...]= (912,23, 24, 45)
print(table)
#tuple use for fixed values
# here tuple length is 2
city_temp: tuple[str, float] = ("Multan", 22.0)
print(city_temp)

#3. Dictionary Type Hints
#Dictionary stores data in key-value pairs.
student5: dict[str, int] = {
    "Math": 90,
    "Physics": 85,
    "Python": 95
}

print(student5)
print(student5["Math"])
print(student5["Python"])

shipment: dict[str, str|int|float] = {
    "id":12,
    "weight": 1.2,
    "content":"phones",
    "status":"shipped"
    
}
# instead of write str|int|float we write Any any we import it
from typing import Any
shipment2: dict[str, Any] = {
    "id":12,
    "weight": 1.2,
    "content":"phones",
    "status":"shipped"
    
}

#Class + Tuple Type Hints

class City:

    def __init__(self, name: str, location: str):
        self.name = name
        self.location = location


city_temp1: tuple[City, float] = (City("Lahore", "PK"), 22.0)

print(city_temp1[0].name)
print(city_temp1[0].location)
print(city_temp1[1])
