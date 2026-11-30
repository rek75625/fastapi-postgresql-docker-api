#  Python Inheritance
"""Inheritance is a fundamental concept in object-oriented programming (OOP) 
that allows a class (called a child or derived class) to inherit attributes
and methods from another class (called a parent or base class). 
This mechanism promotes code reuse, establishes hierarchical relationships between classes, 
and enables the creation of more specialized classes from general ones.

Inheritance implements the “is-a” relationship between classes, 
where a child class represents a more specific version of the parent class. 
For example, a Dog class can inherit from an Animal class because a dog “is-a” type of animal. 
This relationship allows the child class to automatically access all the attributes and methods
of the parent class while adding its own unique functionality.

Python Single Inheritance
Advantages of Single Inheritance
Reusability: Shared logic lives in the parent class and can be used across multiple child classes.
Modularity: Logical separation of generic and specific behaviours.
Simplicity: Easier to trace inheritance paths and maintain codebases.
+-------------+
|  Vehicle    |
|-------------|
| start_engine|
+------+------+
       |
       ▼
+-------------+
|    Car      |
|-------------|
|   drive     |
+-------------+
"""
# Syntax  
class Animal:    # called a parent or base class
    def __init__(self,name):
        self.name = name
        
class Dogs(Animal):    # called a child or derived class
    def __init__(self, name):
        super().__init__(name)

#  Python Hierarchical Inheritance 
"""Hierarchical inheritance is a type of object-oriented programming (OOP) 
structure where multiple subclasses inherit from a single parent class. 
Each child class gets access to the shared attributes and methods of the base class, 
while also defining its own specific behavior.
        +-------------+
        |   Animal    |
        |-------------|
        |  move()     |
        +------+------+
         /          \
        ▼            ▼
+-------------+   +-------------+
|    Bird     |   |    Fish     |
|-------------|   |-------------|
|  move()     |   |  move()     |
+-------------+   +-------------+

"""
# syntax 
class Animal:
  def move(self):
    return "Moves in some way"

class Bird(Animal):
  def move(self):
    return "Flies"

class Fish(Animal):
  def move(self):
    return "Swims"

b = Bird()
f = Fish()

print(b.move())
print(f.move())

# ========================================= #
class Device:
  def power(self):
    return "Powered on"

class Laptop(Device):
  def feature(self):
    return "Portable computing"

class Desktop(Device):
  def feature(self):
    return "High-performance workstation"

l = Laptop()
d = Desktop()

print(l.power())      # Inherited from Device
print(l.feature())    # Specific to Laptop
print(d.power())      # Inherited from Device
print(d.feature())    # Specific to Desktop

"""
Benefits of Hierarchical Inheritance
Efficient reuse: Shared logic is centralized in the parent class.
Cleaner structure: Each subclass can focus on its unique behavior.
Expandable design: New types can be introduced without modifying existing code.
"""

# Python Hybrid Inheritance
"""
Hybrid inheritance in Python combines multiple types of inheritance, such as single, 
multiple, and multilevel inheritance, within a single class hierarchy. 
It allows a class to inherit attributes and methods from multiple parent classes, often through a complex structure. 
Hybrid inheritance is useful for modeling real-world relationships where a class needs behaviors from various sources, 
but it requires careful design to avoid ambiguity, such as the diamond problem.
                 System
               /        \
              ▼          ▼
          Database      API
              ▲          ▲
               \        /
                  App
                  
System: Base class with general functionality.
Database: Inherits from System, adds data storage capabilities.
API: Inherits from System, adds request handling capabilities.
App: Inherits from both Database and API, combining their features.
"""

class System:
  def process(self):
    return "Processing data"

class Database(System):
  def store(self):
    return "Storing data"

class API(System):
  def request(self):
    return "Handling request"

class App(Database, API):
  def describe(self):
    return f"{self.process()}, {self.store()}, {self.request()}"

app = App()
print(app.describe())


# Python Multilevel Inheritance
"""
Multilevel inheritance is a type of class hierarchy in object-oriented programming (OOP) 
where a class inherits from a derived class, forming a chain of inheritance. 
Each level passes down methods and properties, enabling cumulative specialization and reuse.
+--------------+
| LivingBeing  |
|--------------|
| breathe()    |
+------+-------+
       |
       ▼
+--------------+
| Animal       |
|--------------|
| move()       |
+------+-------+
       |
       ▼
+--------------+
| Dog          |
|--------------|
| bark()       |
+--------------+
"""

class LivingBeing:
  def breathe(self):
    return "Breathing"

class Animal(LivingBeing):
  def move(self):
    return "Moving"

class Dog(Animal):
  def bark(self):
    return "Barking"

dog = Dog()
print(dog.breathe())  # Inherited from LivingBeing
print(dog.move())     # Inherited from Animal
print(dog.bark())     # Defined in Dog

#++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++++
class Device:
  def power_on(self):
    return "Device powered on"

class Computer(Device):
  def open_os(self):
    return "OS is loading"

class Laptop(Computer):
  def use_touchpad(self):
    return "Using touchpad"

my_laptop = Laptop()

print(my_laptop.power_on())
print(my_laptop.open_os())
print(my_laptop.use_touchpad())

"""
Benefits and Best Practices of Multilevel Inheritance

Promotes structured layering of functionality.
Each derived class builds upon its predecessor.
Useful when deeper specialization is logically needed.
Helps organize code when behaviors evolve level by level.
"""

# Python Multiple Inheritance

"""Multiple inheritance is a foundational concept in object-oriented programming (OOP) 
where a class can inherit methods and attributes from more than one parent class. 
Python supports this, allowing a subclass to combine functionality from multiple base classes.
+-------------+     +---------------+
|  Keyboard   |     |  Touchscreen  |
|-------------|     |---------------|
| input_method|     | input_method  |
+------+------+     +-------+-------+
       \                  /
        \                /
         ▼              ▼
      +--------------------+
      |      Tablet        |
      |--------------------|
      |    description()   |
      +--------------------+
"""
class Flyer:
  def ability(self):
    return "Can fly"

class Swimmer:
  def ability(self):
    return "Can swim"

class Duck(Flyer, Swimmer):
  pass

d = Duck()
print(d.ability())

#++++++++++++++++++++++++++++++++++++++++++++++++++
class Keyboard:
  def input_method(self):
    return "Typed input"

class Touchscreen:
  def input_method(self):
    return "Touch input"

class Tablet(Keyboard, Touchscreen):
  def description(self):
    return "Tablet can accept multiple input types"

my_tablet = Tablet()
print(my_tablet.input_method())   # Inherited from Keyboard (first in order)
print(my_tablet.description())    # Defined in Tablet
