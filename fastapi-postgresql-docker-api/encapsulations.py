# Encapsulation in Python

"""
It is an object-oriented programming (OOP) principle that bundles data (attributes) and the methods that operate 
on that data into a single unit—a class—while restricting direct outside access to protect the object's internal state.
Unlike languages such as Java or C++, Python does not use strict public, private, or protected keywords. 
Instead, it relies on naming conventions and name mangling:

Access Modifiers in Python

Modifier	Syntax	Behavior & Convention
Public	self.name	Accessible from anywhere inside or outside the class.
Protected	self._name	A convention signaling that the attribute is for internal 
class or subclass use only. Python does not block external access.
Private	self.__name	Triggers name mangling (internally renamed to _ClassName__name), 
preventing direct external access or accidental overriding in subclasses.

1. Public Members
Public members are variables or methods that can be accessed from anywhere inside the class, 
outside the class or from other modules. By default, all members in Python are public. 
They are defined without any underscore prefix (e.g., self.name).

Example: This example shows how a public attribute (name) and a public method (display_name) 
can be accessed from outside the class using an object.
"""
class Employee:
    def __init__(self, name):
        self.name = name   # public attribute

    def display_name(self):   # public method
        print(self.name)

emp = Employee("John")
emp.display_name()   # Accessible
print(emp.name)      # Accessible

"""
2. Protected members
Protected members are variables or methods that are intended to be accessed only within the class and its subclasses. 
They are not strictly private but should be treated as internal. 
In Python, protected members are defined with a single underscore prefix (e.g., self._name).

Example: This example shows how a protected attribute (_age) can be accessed within a subclass, 
demonstrating that protected members are meant for use within the class and its subclasses.
"""
class Employee:
    def __init__(self, name, age):
        self.name = name       # public
        self._age = age        # protected

class SubEmployee(Employee):
    def show_age(self):
        print("Age:", self._age)   # Accessible in subclass

emp = SubEmployee("Ross", 30)
print(emp.name)        # Public accessible
emp.show_age()         # Protected accessed through subclass

"""
3. Private members
Private members are variables or methods that cannot be accessed directly from outside the class. 
They are used to restrict access and protect internal data. In Python, private members are 
defined with a double underscore prefix (e.g., self.__salary).

Python uses name mangling, where the interpreter internally renames the variable 
(for eg, __salary becomes _ClassName__salary). This discourages direct access from outside the class, 
although it does not create strict privacy like other languages.

Example: This example shows how a private attribute (__salary) is accessed within the class using a public method, 
demonstrating that private members cannot be accessed directly from outside the class.
"""
class Employee:
    def __init__(self, name, salary):
        self.name = name          # public
        self.__salary = salary    # private

    def show_salary(self):
        print("Salary:", self.__salary)

emp = Employee("Robert", 60000)
print(emp.name)          # Public accessible
emp.show_salary()        # Accessing private correctly
# print(emp.__salary)    # Error: Not accessible directly

"""
Example Using @property (Getters & Setters)

The standard Pythonic way to expose and validate private or protected data is by using the @property decorator 
rather than writing Java-style get_x() and set_x() methods.

Why Use Encapsulation?

• Data integrity. You can validate values inside setters before modifying 
the internal state (e.g., preventing negative balances or invalid ages).
• Code maintainability. You can change how data is stored or calculated internally without 
breaking external code that relies on your class's public methods.
• Reduced complexity. Users of your class only interact with a clean 
public interface without needing to understand the internal implementation
"""
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance  # Private attribute

    @property
    def balance(self):
        """Getter: allows read access like a normal attribute."""
        return self.__balance

    @balance.setter
    def balance(self, amount):
        """Setter: validates data before updating."""
        if amount < 0:
            raise ValueError("Balance cannot be negative.")
        self.__balance = amount

account = BankAccount(100)
print(account.balance)  # Output: 100

account.balance = 250   # Calls the setter
# account.__balance     # Raises AttributeError
