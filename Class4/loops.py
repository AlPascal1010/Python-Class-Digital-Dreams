# for Loop
#Syntax
# for variable in sequence:
#       # code to execute

# for i in range(5):
#     print("Pascal")
    
# for num in range(2,10):
#     print(num)
    
# for even in range(1, 10, 2):
#     print(even)

# num = 5

# for i in range(1, 13):
#     print(num, "X", i, "=", num*i)
    
#####################################
# While Loop,
# Syntax
# While condition:
#       # code to execute
#       # increment: needed so you wont have an infinite loop
# Also take note of your conditions too, thw wrong condition will give you an infinite loop
# x = 1

# while  x != 10:
#     print("make a Guess btw 1 to 10")
#     x = int(input("enter the correct number: "))



# Difference btw while and for loop
# while loops
# 1. used to repeat instructions while a condition is true
# 2. often used when the number of repetitions is not known beforehand
# 3. depends on a condition

# For loops
# 1. used to repeat instructions over a sequence or a known range
# 2. often used when the number of repetition is known
# 3. commonly uses range()

# Using the break and continue statements


# break statement
# for num in range(1, 10):
#     password = input("Enter your Password: ")
#     if password == "Pascal" and num<=6:
#         break
    
#     print("incorrect Password")
    
# continue statement
# for x in range(1, 10):
#     if x == 5:
#         continue
    
#     print(x)
    
    
# using loops and conditional statement, create a python program that describes a number as odd or even, between the range of 1 to 10

for numx in range(1, 11):
    
    if numx % 2 == 0:
        print(numx, " is even")
    else:
        print(numx, " is odd")