# A parameter is a variable listed inside a function's parentheses that receives a value.
# Syntax:
# def function_name(parameter):
    # code
def student_info(name):
    print("My name is", name)
student_info("Ahmed")

# Multiple Parameters: Multiple parameters allow a function to receive more than one value.
# Syntax:
# def function_name(parameter1, parameter2):
    # code
# function_name(argument1, argument2)

def employee_info(name, salary):
    print("Employee name:", name)
    print("Employee salary:", salary)
employee_info("Ali", 50000)

# Positional Arguments:
# Positional arguments are values passed to a function in the same order as its parameters.
# Syntax:
# def function_name(parameter1, parameter2):
#     print(parameter1)
#     print(parameter2)
# function_name(argument1, argument2)

def product_info(product_name, price):
    print("name:", product_name)
    print("price:", price)
product_info("Laptop", 75000)

# Keyword Arguments:
# Keyword arguments are values passed to a function using parameter names.
# Syntax:
# def function_name(parameter1, parameter2):
#     print(parameter1)
#     print(parameter2)
# function_name(parameter2=value2, parameter1=value1)
def product_details(product_name, price):
    print("Product name:", product_name)
    print("Price:", price)
product_details(product_name="Laptop", price=75000)