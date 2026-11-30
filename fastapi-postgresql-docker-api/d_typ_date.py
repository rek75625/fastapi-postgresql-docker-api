"""
Python Data Types
Python is a strongly typed language, in the sense that at runtime it prevents typing errors and it engages in 
little implicit type conversion or casting, i.e. converting one type to another without 
a specific call to a conversion function.
"""
codecademy = 575
codecademy = "575 broadway"

"""
After line 1, codecademy is an int. After line 2, codecademy is a str.

Python includes the following categories of built-in data types:

String type: str
Boolean type: bool
Binary types: bytes, bytearray, memoryview
Number types: int, float, complex
Sequence Types: list, range, tuple
Set types: set, frozenset
Dictionary type: dict
"""
message = "Hello, world!"

print(type(message))
# Output: <class 'str'>

# ========================================================= #

word = "purple"
languages = ("Python", "JavaScript", "Go")

print(isinstance(word, str)) # Output: True
print(isinstance(languages, list)) # Output: False
print(isinstance(languages, tuple)) # Output: True

#  Python Dates
"""
Python has a built-in module called datetime that can be used to create and modify datetime objects.
Because the module comes built-in with Python, installation is not required, 
but we do need to import it at the top of a Python file.

Syntax
import datetime
Creating datetime Objects
The datetime module has three main types available:

date: Returns a date in the year-month-day format.
time: Returns a time in the hour-minute-second format with optional microsecond and timezone information.
datetime: Returns a date and time in the year-month-day and hour-minute-second formats.
Durations between any of these types can be returned by the .timedelta() method.

Dates
.datetime()
Returns a new object with date and time properties.
.strftime()
Format time and date objects into readable strings based on specified patterns.
.strptime()
Parses a string representing a date and time according to a specified format and returns a `datetime` object
.time()
Returns the seconds elapsed since the epoch.
datetime.date()
Returns a date object in the year-month-day format.
datetime.now()
Returns a datetime object representing the current local date and time.
datetime.timedelta()
Returns a timedelta object that represents the total difference between two dates, times, or datetime objects.
"""
