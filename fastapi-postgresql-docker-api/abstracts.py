# Abstraction in Python
"""
Abstraction is the process of hiding implementation details and exposing only the essential functionality to the user. 
It is used to hide the implementation details from the user and expose only necessary parts, 
making the code simpler and easier to interact with.

Real-Life Example
Consider a graphics application that allows users to draw different shapes, such as circles, rectangles 
and triangles. Users can select a shape, resize it or calculate its area without knowing 
the internal calculations used by the application.

Common operations: draw(), resize() and getArea().
Hidden implementation: A circle uses its radius, a rectangle uses its length and width, and a triangle uses 
its base and height to calculate the area.

Working
It separates what an object does from how it performs an operation. It allows developers to define 
common functionality while keeping the internal implementation specific to individual classes.

It mainly involves two elements:

Interface defines the operations available to the user.
Implementation contains the actual logic used to perform those operations.
Example: A user can call a method to calculate and object's area without knowing 
the mathematical formula used internally.

How Python Supports Abstraction
It supports abstraction through different programming features and design approaches. 
these approaches allow developers to work with objects using their available functionality 
rather than depending on their internal implementation.

1. Abstract Base Classes (ABC)
It provide a formal way to define a common interface for related classes. 
They allow developers to specify which methods subclasses must implement using the abc modules.

Abstract methods define the required operations.
Subclasses provide their own implementations.
Abstract classes cannot be instantiated until their abstract requirements are implemented.
Note: For more detail on implementing abstraction using ABC method, refer to our article, 
Abstract Base Class (ABC) in Python. 

2. Duck Typing
Its a programming approach in which an object's suitability is determined by its available methods and 
attributes rather than its class or inheritance hierarchy.

Example: Different objects can be passed to a function as long as they support the required operation. 
This allows developers to work with different objects types without enforcing a common parent class.

3. High-Level Functions and APIs
It provides built-in functions and APIs that hide complex internal operations behind simple interfaces. 
Users can perform operations without knowing how python processes the data internally.

Example: The len() function returns the number of elements in different objects, such as strings, 
lists, tuples and dictionaries, without requiring users to understand their internal data structures.
"""

from abc import ABC, abstractmethod
class democlass(ABC):
   @abstractmethod
   def method1(self):
      print ("abstract method")
      return
   def method2(self):
      print ("concrete method")

class concreteclass(democlass):
   def method1(self):
      super().method1()
      return
      
obj = concreteclass()
obj.method1()
obj.method2()


#+===============================================+#

from abc import ABC, abstractmethod

class Vehicle(ABC):
    @abstractmethod
    def move(self):
        pass

class Car(Vehicle):
    def move(self):
        return "The car moves on the road"

class Boat(Vehicle):
    def move(self):
        return "The boat sails on the water"

# Usage
car = Car()
print(car.move())  # Output: The car moves on the road

boat = Boat()
print(boat.move())  # Ou


"""
1. Duck Typing & typing.Protocol (Structural Subtyping)

In Python, "if it walks like a duck and quacks like a duck, it's a duck." 
You do not always need ABC inheritance to enforce an interface.
• Duck Typing (Runtime): A function simply calls a method on an object, assuming it exists. 
If it doesn't, Python raises an AttributeError at runtime.
• typing.Protocol (Static Type Checking): Introduced in Python 3.8 via the typing module, 
Protocol lets you define an interface for static type checkers (like mypy or your IDE) 
without requiring classes to inherit from it.
"""
from typing import Protocol

# Define the interface without ABC
class Notifier(Protocol):
    def send(self, message: str) -> None:
        ...

# Neither class inherits from Notifier, yet both satisfy the Protocol
class EmailNotifier:
    def send(self, message: str) -> None:
        print(f"Sending Email: {message}")

class SMSNotifier:
    def send(self, message: str) -> None:
        print(f"Sending SMS: {message}")

# Function accepts anything matching the Notifier structure
def alert_user(notifier: Notifier, text: str) -> None:
    notifier.send(text)

alert_user(EmailNotifier(), "Server is down!")
alert_user(SMSNotifier(), "Server is down!")


#================================================================
from abc import ABC, abstractmethod

# 1. Abstract Strategy
class ShippingStrategy(ABC):
    @abstractmethod
    def calculate(self, weight_kg: float) -> float:
        pass

# 2. Concrete Strategies
class StandardShipping(ShippingStrategy):
    def calculate(self, weight_kg: float) -> float:
        return weight_kg * 2.50

class ExpressShipping(ShippingStrategy):
    def calculate(self, weight_kg: float) -> float:
        return (weight_kg * 5.00) + 10.00

# 3. Context Class (relies only on the abstraction)
class Order:
    def __init__(self, weight_kg: float, strategy: ShippingStrategy):
        self.weight_kg = weight_kg
        self.strategy = strategy

    def total_shipping(self) -> float:
        return self.strategy.calculate(self.weight_kg)

# Usage: Swap behaviors cleanly
order = Order(weight_kg=4.0, strategy=StandardShipping())
print(f"Standard: ${order.total_shipping()}")  # $10.00

order.strategy = ExpressShipping()
print(f"Express: ${order.total_shipping()}")   # $30.00
