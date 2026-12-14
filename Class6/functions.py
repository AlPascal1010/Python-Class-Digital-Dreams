# A function allows you to write a block of code once and use it whenever you want, multiple times

# Without a function
# Trying to calculagte the area of 20 or more then one triangles without a function, tou will need to write the code more than one times
# length = 10
# width = 5
# area = length * width

# print(area)

# length = 20
# width = 15
# area = length * width

# print(area)

# using a function
# syntax:
#   def function_name(params):
#       function body/block of code

# def calculate_area():
#     length = 10
#     width = 5
    
#     area = length*width
    
#     print(area)

# calculate_area()

# Creating the function is known as declaring the function
# def greet():
#     print("Welcome to Python programming Class")
    
# # while using the function is called calling it
# greet() #always remember to add the parenthesis when calling a function
# greet()

# functions with parameters
# a parameter is the variable written inside the brackets when defining a function,
# an argument is the actual value assigned to that parameter or supplied to the functions

# def greet(name):
#     print("Hello", name)

# greet("Pascal")
# greet("John")
# greet("Mary")

# def add_numbers(a, b):
#     result = a + b
#     print("The addition of",a, "and", b, "is", result)
    
# # add_numbers(10, 10)
# # add_numbers(20, 10)
# # add_numbers(20, 50)

# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the other number: "))

# add_numbers(num1, num2)

# def student_info(name, age, course):
#     print("Name:", name)
#     print("Age:", age)
#     print("Course:", course)

# student_info("Pascal", 18, "Python studies")

# Using the return statement
# print just allows you to see the result of the function, it doesn't give return it as a value, you just get to see it on the console
# While the return, give you the result as a value so it can be used in anyway that please you, for example in another function, assigned to a variable, or a collection, etc

# def add_numbers(a, b):
#     return a+b

# result = add_numbers(5, 10)
# print(result)

# # imagine i want to use the result of the add_numbers() in another calculation, using the print would be a bad idea, the retun would give me the value so it can be used further

# doubled_result = 2 * result
# print("The result multiplied by 2 is", doubled_result)

# returning multiple values
# def calculate(a, b):
#     addition = a+b
#     subtraction = a-b
#     multiplication = a*b
    
#     return addition, subtraction, multiplication

# sum_result, difference, multi = calculate(20, 10)

# print(sum_result)
# print(difference)
# print(multi)

# Functions and conditions

# def check_result(score):
#     if score >= 50:
#         return "Pass"
#     else:
#         return "Fail"

# result = check_result(15)
# print(result)

# def check_number(number):
#     if number%2 == 0:
#         return "Even"
        
#     else:
#         return "Odd"
    
# print(check_number(10))
# print(check_number(5))

# Functions and Loops
# def display_students(students):
    
#     for student in students:
#         print(student)
    
# students = ["John", "Mary", "David", "Peter"]

# display_students(students)

# calculating the average score

# def calculate_average(scores):
#     total = 0
#     for score in scores:
#         total += score
    
#     average = total/len(scores)
#     return average

scores = [80, 70, 90, 60, 100]
# result = calculate_average(scores)

# print(result)

scores1 = [10, 20, 30]
# result1 = calculate_average(scores1)
# print(result1)

# def find_highest(numbers):
#     highest = numbers[0]
    
#     for number in numbers:
        
#         if number > highest:
#             highest = number
        
#     return highest

# numbers = [10, 45, 20, 80, 35]
# print("Highest Number:", find_highest(numbers))
# print("Highest Score:", find_highest(scores))
# print("Highest Score:", find_highest(scores1))

# Create a simple calculator using functions, 
# requirements:
# Create a function to add the values
# Create a function to subtract the values
# Create a function to multiply the values
# Create a function to divide the values
# Ask the user for 2 numbers,
# also ask for an operator
# call the appropriate function based on the operator to perform the operation
# display the result
# prevent division by zero

def addition(a, b):
    return a+b

def subtraction(a, b):
    return a-b

def multiplication(a, b):
    return a*b

def division(a, b):
    
    if b <= 0:
        return "invalid number"
    
    else:
        return a/b


num1 = int(input("Enter the first Number: "))
num2 = int(input("Enter the second Number: "))

operator = input("Enter the operator for the desires calculation: ")
# result = 0;

if operator == "+":
    result = addition(num1, num2)
    print(result)
    
elif operator == "-":
    result = subtraction(num1, num2)
    print(result)

elif operator == "*":
    result = multiplication(num1, num2)
    print(result)

elif operator == "/":
    result = division(num1, num2)
    print(result)