# Collections In python

# 1. List - Stores Multiple items and can be changed
# 2. Tuple - store multiple items but cannot be changed after creation
# 3. set - store unique items without guaranteed order
# 4. Dictionary - Store information as key-value pair

# Lists
# students = ["John", "Mary", "David", "Peter"]
# print(students)

# print(students[0])

# students[0] = "Pascal"
# print(students[0])

# print(students[1])
# print(students[2])
# print(students[3])

# print(students[0], " is going to visit ", students[1], " and she invited ", students)

# print(students[-2]) # will output David

# Adding an item to the list using append()
# students.append("Collins")
# print(students)

# Adding an item to the list using insert() to specific indexes
# students.insert(0, "George")
# print(students)

# Adding multiple items to the list using extend()
# students.extend(["Samuel", "Luke", "Skywalker"])
# print(students)

# Removing Items using remove()
# students.remove("Luke")
# print(students)

# Removing Items using pop() removes using indexing
# students.pop(6)
# print(students)

# if you dont add an index, pop() will remove the last value in the list
# students.pop()
# print(students)


# Other useful operations on a list
numbers = [10, 20, 30, 40, 50, 20]
print(len(numbers)) # tells you the amount of items on the list
print(30 in numbers) # checks if the value 30 is on the list it will return true
print(numbers.index(40)) # prints out the index of the value in the bracket
print(numbers.count(20)) # prints out the amount of times the value 20 appears in the list