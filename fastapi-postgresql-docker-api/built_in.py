# format() Used to format values into strings.

# Example 1
print(format(25, "d"))
# Output: 25

# Example 2
print(format(3.14159, ".2f"))
# Output: 3.14

# Example 3
print(format(1000, ","))
# Output: 1,000

# all() Returns True if all elements in an iterable are true.

# Example 1
print(all([True, True, True]))
# Output: True

# Example 2
print(all([10, 20, 30]))
# Output: True

# Example 3
print(all([True, False, True]))
# Output: False

# any()  Returns True if at least one element is true.

# Example 1
print(any([True, False, False]))
# Output: True

# Example 2
print(any([0, 0, 5]))
# Output: True

# Example 3
print(any([False, False, False]))
# Output: False

# breakpoint() Starts the Python debugger so you can examine and control program execution.

# Example 1
x = 10
# breakpoint()  # Uncomment to start debugging
print(x)

# Example 2
name = "Ali"
# breakpoint()
print(name)

# Example 3
numbers = [10, 20, 30]
# breakpoint()
print(numbers)

# callable() Checks whether an object can be called like a function.
# Example 1
def greet():
    print("Hello")

print(callable(greet))
# Output: True

# Example 2
x = 100
print(callable(x))
# Output: False

# Example 3
print(callable(len))
# Output: True

# enumerate() Adds an index counter to an iterable.

# Example 1
names = ["Ali", "Ahmed", "Sara"]
print(list(enumerate(names)))
# Output: [(0, 'Ali'), (1, 'Ahmed'), (2, 'Sara')]

# Example 2
colors = ["Red", "Green"]
print(list(enumerate(colors, start=1)))
# Output: [(1, 'Red'), (2, 'Green')]

# Example 3
fruits = ["Apple", "Mango", "Banana"]
for index, fruit in enumerate(fruits):
    print(index, fruit)
# Output:
# 0 Apple
# 1 Mango
# 2 Banana

# eval() Evaluates a Python expression provided as a string.

# Example 1
print(eval("10 + 5"))
# Output: 15

# Example 2
print(eval("20 * 2"))
# Output: 40

# Example 3
x = 10
print(eval("x + 5"))
# Output: 15

# exec() Executes Python code provided as a string.

# Example 1
exec("print('Hello World')")
# Output: Hello World

# Example 2
exec("x = 10\nprint(x)")
# Output: 10

# Example 3
exec("a = 5\nb = 10\nprint(a + b)")
# Output: 15

# filter() Filters elements from an iterable based on a condition.

# Example 1
numbers = [1, 2, 3, 4, 5]
result = filter(lambda x: x > 3, numbers)
print(list(result))
# Output: [4, 5]

# Example 2
numbers = [10, 15, 20, 25]
result = filter(lambda x: x % 2 == 0, numbers)
print(list(result))
# Output: [10, 20]

# Example 3
names = ["Ali", "", "Ahmed", ""]
result = filter(None, names)
print(list(result))
# Output: ['Ali', 'Ahmed']

# hash() Returns the hash value of a hashable object.

# Example 1
print(hash(10))
# Output: 10

# Example 2
print(hash("Python"))
# Output: A hash integer (varies between runs)

# Example 3
print(hash((1, 2, 3)))
# Output: A hash integer

# help() Displays documentation about a Python object.

# Example 1
help(len)

# Example 2
help(str)

# Example 3
help(list)

# isinstance() Checks whether an object belongs to a particular data type or class.

# Example 1
print(isinstance(10, int))
# Output: True

# Example 2
print(isinstance("Hello", str))
# Output: True

# Example 3
print(isinstance(3.14, int))
# Output: False

# issubclass() Checks whether a class inherits from another class.

# Example 1
class Animal:
    pass

class Dog(Animal):
    pass

print(issubclass(Dog, Animal))
# Output: True


# Example 2
class Vehicle:
    pass

class Car(Vehicle):
    pass

print(issubclass(Car, Vehicle))
# Output: True


# Example 3
class Person:
    pass

class Student:
    pass

print(issubclass(Student, Person))
# Output: False

# map() Applies a function to every element of an iterable.

# Example 1
numbers = [1, 2, 3]
result = map(lambda x: x * 2, numbers)
print(list(result))
# Output: [2, 4, 6]

# Example 2
numbers = [1, 2, 3]
result = map(lambda x: x ** 2, numbers)
print(list(result))
# Output: [1, 4, 9]

# Example 3
names = ["ali", "ahmed"]
result = map(str.upper, names)
print(list(result))
# Output: ['ALI', 'AHMED']

# next() Returns the next item from an iterator.

# Example 1
x = iter([10, 20, 30])
print(next(x))
# Output: 10

# Example 2
x = iter(["Ali", "Ahmed"])
print(next(x))
# Output: Ali

# Example 3
x = iter([1, 2, 3])
print(next(x))
print(next(x))
# Output:
# 1
# 2

# staticmethod() Defines a method that does not automatically receive self or cls

# Example 1
class Calculator:
    @staticmethod
    def add(a, b):
        return a + b

print(Calculator.add(5, 3))
# Output: 8


# Example 2
class Math:
    @staticmethod
    def square(x):
        return x * x

print(Math.square(4))
# Output: 16


# Example 3
class Greeting:
    @staticmethod
    def say_hello():
        return "Hello"

print(Greeting.say_hello())
# Output: Hello

# zip() Combines elements from multiple iterables into tuples.

# Example 1
names = ["Ali", "Ahmed"]
ages = [20, 25]

print(list(zip(names, ages)))
# Output: [('Ali', 20), ('Ahmed', 25)]


# Example 2
numbers = [1, 2, 3]
letters = ["A", "B", "C"]

print(list(zip(numbers, letters)))
# Output: [(1, 'A'), (2, 'B'), (3, 'C')]


# Example 3
a = [10, 20]
b = [30, 40]
c = [50, 60]

print(list(zip(a, b, c)))
# Output: [(10, 30, 50), (20, 40, 60)]