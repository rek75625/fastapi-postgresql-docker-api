# Python Operators
"""
Operators in Python programming are special symbols or keywords that perform operations on variables and values. They are fundamental building blocks that allow developers to manipulate data, perform calculations, make comparisons, and control program flow. Python operators take one or more operands (values or variables) and produce a result based on the specific operation being performed. There are seven different operators in Python:

Arithmetic Operators: Used to perform mathematical calculations like addition, subtraction, multiplication, and division.
Assignment Operators: Used to assign values to variables and update them with operations.
Comparison Operators: Used to compare two values and return a Boolean result (True or False).
Logical Operators: Used to combine multiple conditions and return a Boolean outcome.
Bitwise Operators: Used to perform operations at the binary (bit) level on integers.
Membership Operators: Used to test whether a value exists within a sequence such as a list or string.
Identity Operators: Used to check whether two variables refer to the exact same object in memory.
"""
# Arithmetic Operators
# Arithmetic operators perform mathematical operations on numeric values such as addition, subtraction, multiplication, and division. These operators are essential for mathematical calculations, data processing, and numerical computations in Python programs.

# These are the arithmetic operators available in Python:

# Operator  Name            Description                                         Example
# +         Addition        Adds two operands                                   x + y
# -         Subtraction     Subtracts right operand from left operand           x - y
# *         Multiplication  Multiplies two operands                             x * y
# /         Division        Divides left operand by right operand               x / y
# %         Modulus         Returns remainder of division                       x % y
# **        Exponentiation  Raises left operand to power of right operand       x ** y
# //        Floor Division  Returns floor of division result                    x // y

# Example of Arithmetic Operator in Python
# Shopping cart total calculation
item_price = 25.99
quantity = 3
tax_rate = 0.08

# Calculate subtotal using multiplication
subtotal = item_price * quantity

# Calculate tax using multiplication
tax_amount = subtotal * tax_rate

# Calculate total using addition
total = subtotal + tax_amount

# Calculate change from $100 using subtraction
payment = 100.00
change = payment - total

# Display results
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax: ${tax_amount:.2f}")
print(f"Total: ${total:.2f}")
print(f"Change: ${change:.2f}")

# The output of this code is:
# Subtotal: $77.97
# Tax: $6.24
# Total: $84.21
# Change: $15.79

# This example demonstrates arithmetic operators in a real-world shopping scenario where multiplication calculates subtotal and tax, addition finds the final total, and subtraction determines change.


# Assignment Operators
# Assignment operators are used to assign values to variables and can simultaneously perform arithmetic operations during the assignment process. These operators provide a shorthand way to update variable values by combining an arithmetic operation with assignment.

# These are the assignment operators available in Python:

# Operator  Name                        Description                 Example     Equivalent
# =         Assignment                  Assigns value to variable   x = 5       x = 5
# +=        Addition Assignment         Adds and assigns            x += 3      x = x + 3
# -=        Subtraction Assignment      Subtracts and assigns       x -= 3      x = x - 3
# *=        Multiplication Assignment   Multiplies and assigns      x *= 3      x = x * 3
# /=        Division Assignment         Divides and assigns         x /= 3      x = x / 3
# %=        Modulus Assignment          Applies modulus and assigns x %= 3      x = x % 3
# **=       Exponent Assignment         Raises to power and assigns x **= 3     x = x ** 3
# //=       Floor Division Assignment   Floor divides and assigns   x //= 3     x = x // 3

# Example of Python’s Assignment Operator
# Initial account balance
account_balance = 1000.00

# Deposit money using addition assignment
deposit_amount = 250.00
account_balance += deposit_amount
print(f"After deposit: ${account_balance:.2f}")

# Withdraw money using subtraction assignment
withdrawal_amount = 75.00
account_balance -= withdrawal_amount
print(f"After withdrawal: ${account_balance:.2f}")

# Apply monthly interest using multiplication assignment
monthly_interest_rate = 1.005  # 0.5% interest
account_balance *= monthly_interest_rate
print(f"After interest: ${account_balance:.2f}")

# Calculate service fee using division assignment
service_fee_rate = 0.02  # 2% service fee
fee_amount = account_balance
fee_amount *= service_fee_rate
account_balance -= fee_amount
print(f"Final balance: ${account_balance:.2f}")

# The output of this code is:
# After deposit: $1250.00
# After withdrawal: $1175.00
# After interest: $1180.88
# Final balance: $1157.26

# This example shows how assignment operators streamline financial calculations by combining operations with assignments in a bank account management system.


# Comparison Operators
# Comparison operators are used to compare two values and return a Boolean result (True or False). These operators are fundamental for decision-making in programs, allowing developers to create conditional logic, validate data, and control program flow. They work with numbers, strings, and other comparable data types, making them essential for sorting, filtering, and validation operations.

# These are the comparison operators available in Python:

# Operator  Name                        Description                                     Example
# ==        Equal                       Returns True if operands are equal              x == y
# !=        Not Equal                   Returns True if operands are not equal          x != y
# >         Greater Than                Returns True if left operand is greater         x > y
# <         Less Than                   Returns True if left operand is smaller         x < y
# >=        Greater Than or Equal       Returns True if left operand is greater or equal x >= y
# <=        Less Than or Equal          Returns True if left operand is less or equal   x <= y

# Example of Comparison Operators in Python
# Student test scores
student_score = 87
passing_score = 60
honor_roll_score = 90
perfect_score = 100

# Check if student passed using greater than or equal
passed = student_score >= passing_score
print(f"Student passed: {passed}")

# Check if student made honor roll using greater than or equal
honor_roll = student_score >= honor_roll_score
print(f"Honor roll: {honor_roll}")

# Check if student got perfect score using equal
perfect = student_score == perfect_score
print(f"Perfect score: {perfect}")

# Check if student needs improvement using less than
needs_improvement = student_score < passing_score
print(f"Needs improvement: {needs_improvement}")

# Compare with class average
class_average = 82
above_average = student_score > class_average
print(f"Above class average: {above_average}")

# The output of this code is:
# Student passed: True
# Honor roll: False
# Perfect score: False
# Needs improvement: False
# Above class average: True

# This example demonstrates comparison operators in an educational context where different score thresholds determine student performance levels.


# Logical Operators
# Logical operators perform logical operations on Boolean values and expressions, returning Boolean results based on the logical relationship between operands. These operators are crucial for creating complex conditional statements, combining multiple conditions, and implementing decision-making logic in programs.

# These are the logical operators available in Python:

# Operator  Name        Description                                     Example
# and       Logical AND Returns True if both operands are True          x and y
# or        Logical OR  Returns True if at least one operand is True    x or y
# not       Logical NOT Returns opposite Boolean value                  not x

# Example of Python’s Logical Operators
# User credentials and permissions
user_authenticated = True
user_role = "admin"
account_active = True
maintenance_mode = False

# Check if user can access admin panel using 'and'
admin_access = user_authenticated and user_role == "admin" and account_active
print(f"Admin access granted: {admin_access}")

# Check if user can access system using 'or'
basic_access = user_authenticated and account_active or user_role == "guest"
print(f"Basic access granted: {basic_access}")

# Check if system is available using 'not'
system_available = not maintenance_mode and account_active
print(f"System available: {system_available}")

# Complex access control logic
full_access = (user_authenticated and account_active) and (user_role == "admin" or user_role == "moderator") and not maintenance_mode
print(f"Full access granted: {full_access}")

# The output of this code is:
# Admin access granted: True
# Basic access granted: True
# System available: True
# Full access granted: True


# Identity Operators
# Identity operators compare the memory location of two objects to determine if they refer to the same object in memory, rather than comparing their values. These operators are particularly useful for checking object references, validating None values, and understanding Python’s object model. They help distinguish between objects that have the same value versus objects that are actually the same instance.

# These are the identity operators available in Python:

# Operator  Name            Description                                         Example
# is        Identity        Returns True if operands are the same object        x is y
# is not    Not Identity    Returns True if operands are not the same object    x is not y
