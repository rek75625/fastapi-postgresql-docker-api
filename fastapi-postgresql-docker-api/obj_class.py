#  Python Classes

""" 
Classes are templates used to define the properties and methods of objects in code. 
They can describe the kinds of data that the class holds, and also how a programmer interacts with that data.

The usage of classes are a key element of object-oriented programming (OOP) 
where “class instances” are created to implement design principles such as inheritance and encapsulation.

Creating a Class
In Python, classes are defined using the class keyword. 
The first letter of the name of the class is always capitalized. 
For instance, the first letter of the Home class in the below example, i.e., ‘H’, is capitalized:
"""
class Home:
    pass     # Class body starts here

"""
In the class body, the self keyword, followed by a period ., can be used to call its methods and 
access its variables, as shown in the __init__() dunder method 

Python Dunder Methods : 
Dunder Methods, alternatively known as magic methods, use a special syntax to perform class-specific operations in Python. Here, “dunder” is the short for “double underscores”. The operations that it performs include the following:

Performing arithmetic operations on numeric-type attributes.
Initializing a new class instance and binding any necessary attributes.
Overloading certain methods to make their behaviors unique to that class.

Dunder Methods
__init__()
Initializes a newly created object and is called each time a new class instance is created.
__new__()
Creates a new instance of a class.
__repr__()
Returns the string representation of the class
__str__()
Returns a reader-friendly string representation of a class object.

Syntax
class ClassName:
  __methodname__(self, param1, param2, ... paramN):
    # Method body here
"""
class Home:
  def __init__(self, rooms):
    self.rooms = rooms

myHome = Home(4) # Class Instances --> Objects can be created or instantiated from classes. 
# These objects are known as class instances and are created by setting a variable equal to the 
# class name followed by parentheses ():

"""
Attributes
Class attributes are variables that are defined outside of all methods and have the same value 
for every instance of the class. They also can be accessed via the class name rather than the instance name. 
Setting the variable via the class name will change it for all instances.

Note: Setting it via an instance name will break the connection for that instance.
"""

class Bird:
  # Class attribute
  is_hungry = True

parakeet = Bird()
parrot = Bird()


print("Birds are hungry!")
print("Feeding birds...")

parakeet.is_hungry = False
parrot.is_hungry = False

print("Birds fed!")

"""
Methods
Methods are functions defined as part of a class. The first parameter for any class method, 
including dunder methods, is the actual object calling the method, usually called self.

The following is a slight modification of the Bird class from the previous section:
"""
class Bird:
  # Class attribute
  is_hungry = True

  def feed_bird(self, food):
    if(self.is_hungry):
      self.is_hungry = False
      print(f"Feeding with {food}. Bird fed!")
    else:
      print("Bird already ate.")

sparrow = Bird()

sparrow.feed_bird('seeds')
sparrow.feed_bird('oats')

"""
Static Methods
It is also possible to create a method that only applies to the class itself, not instances of the class. 
These can be distinguished with @classmethod and @staticmethod:
"""
class Home:
  name="Code Ninja"
  rooms = 4
  stories = 2

  @staticmethod
  def is_on_market(home):
    if(home.name == ""):
      return True
    else:
      return False

  @classmethod
  def paint_wall(self, color):
    return f"Painting wall with the color {color}."

home = Home()

print(Home.is_on_market(home))
# Output: False
