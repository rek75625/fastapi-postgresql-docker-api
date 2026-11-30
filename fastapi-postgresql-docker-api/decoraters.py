# Python Decorators
"""
Decorators are a structural design pattern which wrap the original object, 
to add extra functionality dynamically, without modifying the original object. 
Decorators are usually used to run code before and/or after a function. 
Thus, they decorate the function with additional functionality, without changing the original function. 
They can also be used to alter the functionality of methods and classes.

Creating Decorators
Functions in Python are first class objects: they can be assigned to variables, passed into functions as arguments, 
returned from functions and declared inside functions.

With that in mind, a decorator can be created using functions or classes.

Decorator using Functions
The general syntax for creating a decorator using functions is as follows:
"""
def decorator_name(original_function):

  def wrapper():
    # Code can be executed before the original function call

    original_function()

    # Code can be executed after the original function call

  return wrapper

# +++++++++++++++++++++++++++++++++++++++++++++++++++++++++
# Define a function called upper_case_decorator() which will act as a decorator with parameter original_function

def upper_case_decorator(original_function):

  # Creating the wrapper to wrap additional code around the original function
  def wrapper():

    # Code can be executed before the original function
    print(f"'{original_function.__name__}' function execution will start now.")

    # Original function call with the upper cased argument
    result = original_function("arg1")

    # Code can be executed after the original function
    result = result.upper()
    return result

  # Return the wrapper function
  return wrapper

# Decorator using Classes
# The general syntax for creating a decorator using classes is as follows:

class decorator:

  def __init__(self, original_function):
    self.original_function = original_function


  def __call__(self):
    # Code can be executed before the original function

    # Original function call with the upper cased argument
    self.original_function()

    # Code can be executed after the original function


"""
Applying Decorator to a Function
The decorators created above accept an argument called original_function which can be any function. 
Therefore, we create a greeting() function and decorate it with the @upper_case_decorator.
"""
def greeting():
  return "hello Dharma"

# Without using the @decorator syntax

greeting = upper_case_decorator(greeting)

print(greeting())
# Output: HELLO DHARMA

# Using the @decorator syntax

@upper_case_decorator
def greeting():
  return 'hello Dharma'

print(greeting())
# Output: HELLO DHARMA

# @upper_case_decorator_with_class
def farewell():
  return 'bye'

farewell()
# Output: BYE


"""
Passing arguments to the Decorated functions
Arguments can be passed to the original function by creating parameters in the wrapper() function.

Eg: arg1 is the parameter that the original function greeting() requires. 
Thus, the wrapper() function receives it and passes it along to the original function call.
"""
def decorator_wrapper_to_accept_decorator_arguments(decorator_arg1, decorator_arg2):

    def decorator(original_function):

        def wrapper(*args, **kwargs):
            original_function(args, kwargs)

        return wrapper

    # (IMPORTANT)
    return decorator

@decorator_wrapper_to_accept_decorator_arguments('value 1', 'value 2')
def function_name(arg):
  # statements
  pass

def upper_case_decorator_wrapper(number_of_times_to_greet):
    def upper_case_decorator(original_function):

        def wrapper(*arg1, **kwargs):

            result = ""
            for i in range(number_of_times_to_greet):
                result += original_function(*arg1, **kwargs)
            result = result.upper()
            return result
        return wrapper

    return upper_case_decorator


@upper_case_decorator_wrapper(1)
def greeting(arg1):
    return arg1 + "!"


@upper_case_decorator_wrapper(2)
def greeting_twice(arg1):
    return arg1 + "!"


print(greeting('hi'))
# output:
# HI!

print(greeting_twice('hi'))
# output:
# HI!HI!



# help() with Decorators

def upper_case_decorator(original_function):

    def wrapper():
        """decorates a function by uppercasing the return value"""

        result = original_function()
        result = result.upper()
        return result

    return wrapper

@upper_case_decorator
def greeting():
    """ returns a str greeting """
    return 'hello Dharma'

print(greeting.__name__)
print(greeting.__doc__)


# output:
# wrapper
# decorates a function by uppercasing the return value

