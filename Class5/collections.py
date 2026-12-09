# Collections In python

# 1. List - Stores Multiple items and can be changed
# 2. Tuple - store multiple items but cannot be changed after creation
# 3. set - store unique items without guaranteed order
# 4. Dictionary - Store information as key-value pair

# Lists - A List is a collection that stores multiple values in a single variable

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

# removing items uding del
# del students[0]
# print(students)

# Removing Items using pop() removes using indexing
# students.pop(6)
# print(students)

# if you dont add an index, pop() will remove the last value in the list
# students.pop()
# print(students)


# Other useful operations on a list
# numbers = [10, 20, 30, 40, 50, 20]
# print(len(numbers)) # tells you the amount of items on the list
# print(30 in numbers) # checks if the value 30 is on the list it will return true
# print(numbers.index(40)) # prints out the index of the value in the bracket
# print(numbers.count(20)) # prints out the amount of times the value 20 appears in the list

# Looping through a List
# for student in students:
#     print(student)


# Python Tuples

# A Tuple is a collection used to store multiple values, similar to the list, but the main difference is that a tuple cannot be modified after it has been created

# colors = ("red", "blue", "green", "Yellow")
# print(colors)

# accessing item with indexing
# print(colors[0])
# print(colors[1])
# print(colors[-1])
# print(colors[-4])

# Trying to Modify the tuple
# colors[1] = "Black"
# print(colors)

# some useful tuple operations
# numbers = (10, 20, 30, 20, 40)

# print(len(numbers)) # tells you the amount of items on the tuple which is 5
# print(numbers.count(20)) # prints out the amount of times the value 20 appears in the list which is 2
# print(numbers.index(30)) # prints out the index of the value in the bracket which is 2

weekdays = ("Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday") # tuples are best used when we have things that we do not want to change or things that do not change

# Python Sets
# a Set is a collection that stores unique values, the thing to note is that a set cannot contain duplicate of the same value
# numbers = {1, 2, 3, 4, 5}
# print(numbers)
# numbers = {1, 2, 2, 3,3,3, 4,4, 5,5}
# print(numbers)

# students = {"John","John",  "Mary","mary", "David","david", "Peter", "John", "Mary", "David", "peter"}
# print(students)

# # Adding items to Sets
# numbers.add("Teal")
# print(numbers)

# # Removing items
# students.remove("peter")
# print(students)
# # if the item yu want to remove doesn't exist, it will return and error
# # numbers.remove(10)
# # print(numbers)
# # to avoid getting the error you can use discard instead of remove
# numbers.discard(10)
# numbers.discard(5)
# print(numbers)

# Operations that can be performed on sets
# union - Combines items from two sets without duplicates
# set1 = {1,2,3}
# set2 = {3,4,5}

# print(set1.union(set2))

# # intersection - returns items that exist in both sets
# print(set1.intersection(set2))

# # Difference - returns items that exist only in the first set and not the second set
# print(set1.difference(set2))
# print(set2.difference(set1))

# medicine = {"gina", "agozie", "peace", "favour", "martins"}
# engineering = {"gina", "pascal", "peace", "agozie", "george"}

# # Convert this into sets and identify students registered for both courses
# print(medicine.intersection(engineering))

# Python Dictionary
# a dictionary is a collection that stores information using key-value pairs
# Name(key): "John"(Value)
# age(key): 18(Value)

student = {
    "name": "John",
    "age": 18,
    "gender": "Male",
    "department": "Computer Engineering",
}

print(student)

# accessing items in dictionaries
print(student["name"])
print(student["age"])

# using the get()
print(student.get("department"))

# updating information
student["age"] = 20
print(student["age"])

# removing items using pop
# student.pop("gender")
# print(student)

# looping through a dictionary
for key, value in student.items():
    print(key, ":", value)