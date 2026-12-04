# Conditional Statement:
# # if, elis, else

## conditional operators
# ==  - equal t0
# !=  - not equals to
# >   - greater than
# <   - Less than
# <=  - Less than or equal to
# >=  - greater than or equal to

# print(1 != 1)

# if statement
# syntax: if condition:
#            Code execute if condition is true

age = 20

# if age <= 18:
#     print("You are above 18")
    

# if-else statement
# Syntax: if condition:
#              Code executes if true
#         else:
#              Code execute is false

# if age <= 18:
#     print("You are above 18")
# else:
#     print("You are below 18")


# elif statement
# syntax:
# if condition1:
#       code executes if condition1 is true
# elif condition2:
#       code executes if condition2 is true
# elif condition3:
#       code executes if condition3 is true
# else:
#       code executes if all conditions are false

# score = int(input("Enter Your score"))

# if score >= 70:
#     print("Grade = A")
# elif score >= 60:
#     print("Grade = B")
# elif score >= 50:
#     print("Grade = C")
# elif score >= 45:
#     print("Grade = D")
# elif score >= 101:
#     print("Grade = invalid score")
# else:
#     print("Grade = F")



## Class work
# A simple atm system: build an atm system logic where a user inputs the amount he wants to withdraw and this is compared to his account balance, if the amount to be withdrawn is greater than the balance then the system should print "insufficient funds", if not then  it should print out the amount withdrawn and deduct it from his balance and also print out the available balance

# Correction
# accBalance = 50000

# withdrawn_amt = int(input("How much do you want to withdraw: "))

# if withdrawn_amt >= accBalance:
#     print("Insufficient funds")
# else:
#     print("You withdrew: ", withdrawn_amt)
#     accBalance = accBalance - withdrawn_amt
#     print("You account Balance is: ", accBalance)


# Logical Operators
# and - Both conditions are true
# or  - Checks if oneof the 2 conditions are true
# not - reverse the boolean result

age = 25
has_id = True

# if age == 25 and has_id == True: # both conditions has to be true
#     print("You can vote or something")
# else:
#     print("get out of here")

# if age == 25 or has_id == False: # one of the conditions has to be true
#     print("You can vote or something")
# else:
#     print("get out of here")
    

is_raining = False
if not is_raining: #false
    print ("You can't go outside")
else:
    print("You can go outside")
    
print(not is_raining)