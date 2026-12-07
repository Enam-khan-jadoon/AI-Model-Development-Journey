# The return statement sends a value back from a function to the place where it was called.
# Syntax: 
# def function_name():
    # return value
# result = function_name()
def calculate_total():
    return 100 + 200
total = calculate_total()
print(total)

# Difference between print and return
# # print() displays a value on the screen, while return sends a value back from a function.
def multiply():
    print(5 * 4)
    return 5 * 4
result = multiply()
print(result)

# Using return value in further calculations
# # A returned value can be stored in a variable and used in further calculations.
# Syntax:

# def function_name():
#     return value
# result = function_name()
# final_result = result + another_value
# print(final_result)

def calculate_salary():
    return 50000
salary = calculate_salary()
total = salary + 10000
print(total)

# Return with parameters
# A function can accept parameters, perform a calculation, and return the result.
def calculate_total(price, tax):
    return price + tax
total = calculate_total(1000, 150)
print(total)

# A function can accept an employee's salary and bonus as parameters and return their total income.
def calculate_employee_income(salary, bonus):
    return salary + bonus
total_income = calculate_employee_income(75000, 15000)
print(total_income)