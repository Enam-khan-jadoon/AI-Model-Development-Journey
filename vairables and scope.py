# Local variable:
# # A local variable is a variable created inside a function and can only be used inside that function.
# Syntax:

# def function_name():
    # variable_name = value
    # print(variable_name)
# function_name()

def calculate_bonus():
    bonus = 1000
    print(bonus)
calculate_bonus()
# print(bonus)

# Global variables:
# A global variable is a variable created outside a function and can be accessed from different parts of the program.
# Syntax:

# variable_name = value
# def function_name():
#     print(variable_name)
# function_name()
# print(variable_name)

company = "OpenAI"
def show_company():
    print(company)
show_company()
print(company)

# global Keyword:
# The global keyword allows a function to change the value of a global variable.
# Syntax:

# variable_name = value
# def function_name():
#     global variable_name
#     variable_name = new_value
# function_name()

balance = 10000
def update_balance():
    global balance
    balance = 15000
update_balance()
print(balance)


company = "OpenAI"
def employee_salary(name = "Guest", salary = 50000, bonus = 5000):
    print("Company Name:", company)
    print("Employee Name:", name)
    print("Total salary:", salary + bonus)
employee_salary()


company = "OpenAI"
def employee_salary(name = "Guest", salary = 50000, bonus = 5000):
    print("Company Name:", company)
    print("Employee Name:", name)
    print("Total salary:", salary + bonus)
employee_salary("Ahmed", 60000, 10000)
print("Company Outside Function:", company)