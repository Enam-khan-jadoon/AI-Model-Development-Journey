# Default Arguments:
# A default argument is a value that Python uses for a parameter when no value is provided during a function call.
# Syntax:
# def function_name(parameter="default value"):
#     # Function body
#     print(parameter)
def introduce(name= "Guest"):
    print("My name is", name)
introduce()

def introduce(name= "Guest"):
    print("My name is", name)
introduce("Ahmed")

# Multiple default arguments:
# Multiple default arguments allow a function to use preset values for more than one parameter when values are not provided.
# Another definition
# Multiple default arguments allow a function to set default values for more than one parameter.
# Syntax:

# def function_name(parameter1="default1", parameter2="default2"):
#     print(parameter1)
#     print(parameter2)
# function_name()

def employee_info(name = "Unknown", department= "IT"):
    print("Employee Name:", name)
    print("Department:", department)
employee_info()

def employee_info(name = "Unknown", department= "IT"):
    print("Employee Name:", name)
    print("Department:", department)
employee_info("Ahmed", "HR")

# Positional Arguments with Default Arguments
# Positional arguments are assigned to parameters based on their position in the function call.
# Syntax:

# def function_name(parameter1, parameter2="default"):
#     print(parameter1)
#     print(parameter2)
# function_name("value1")

def product_info(product_name, price = 1000):
    print("Product name:", product_name)
    print("Price:", price)
product_info("Laptop")

def product_info(product_name, price = 1000):
    print("Product name:", product_name)
    print("Price:", price)
product_info("Mobile", 50000)