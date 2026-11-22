
# ============================================================
#                  PYTHON DICTIONARY METHODS
# ============================================================

# A dictionary is a collection of key-value pairs in Python.
# Dictionaries are mutable and store data using keys and values.


# ------------------------------------------------------------
# Example 1: Dictionary inside a List
# ------------------------------------------------------------

student = [
    {'name': 'suruchi', 'id': 101},
    {'name': 'sneha', 'id': 102}
]

# Accessing values of the first dictionary
print(student[0].values())


# ------------------------------------------------------------
# Example 2: Accessing Values from Multiple Dictionaries
# ------------------------------------------------------------

students_info = [
    {'name': 'suruchi', 'id': 101, 'course': 'dsda'},
    {'name': 'sneha', 'id': 102, 'course': 'python'},
    {'name': 'pallavi', 'id': 103, 'course': 'java'}
]

# Accessing values of the third dictionary
print(students_info[2].values())


# ============================================================
#                    DICTIONARY METHODS
# ============================================================


# ------------------------------------------------------------
# 1. get() Method
# ------------------------------------------------------------

# Definition:
# The get() method returns the value of the specified key.
# If the key does not exist, it returns None by default
# instead of raising a KeyError.

student = {
    'name': 'suruchi',
    'age': 22,
    'course': 'dsda'
}

print(student.get('name'))
print(student.get('id'))


# ------------------------------------------------------------
# 2. update() Method
# ------------------------------------------------------------

# Definition:
# The update() method adds new key-value pairs to a dictionary
# or updates the values of existing keys.

students = {
    'name': 'suruchi',
    'age': 22,
    'course': 'dsda'
}

students.update({'name': 'sneha'})

print(students)


# ------------------------------------------------------------
# 3. pop() Method
# ------------------------------------------------------------

# Definition:
# The pop() method removes the specified key from a dictionary
# and returns its value.

student = {
    'name': 'suruchi',
    'roll no': 101,
    'course': 'dsda'
}

student.pop('roll no')

print(student)


# ------------------------------------------------------------
# 4. keys() Method
# ------------------------------------------------------------

# Definition:
# The keys() method returns a view object containing
# all the keys of the dictionary.

employees = {
    'name': 'priya',
    'city': 'delhi',
    'age': 25
}

print(employees.keys())


# ------------------------------------------------------------
# 5. values() Method
# ------------------------------------------------------------

# Definition:
# The values() method returns a view object containing
# all the values of the dictionary.

employees = {
    'name': 'priya',
    'city': 'delhi',
    'age': 25
}

print(employees.values())


# ------------------------------------------------------------
# 6. items() Method
# ------------------------------------------------------------

# Definition:
# The items() method returns a view object containing
# all key-value pairs as tuples.

student_detail = {
    'name': 'priya',
    'city': 'delhi',
    'age': 25
}

print(student_detail.items())


# ------------------------------------------------------------
# 7. clear() Method
# ------------------------------------------------------------

# Definition:
# The clear() method removes all key-value pairs
# from the dictionary.

student_detail = {
    'name': 'priya',
    'city': 'delhi',
    'age': 25
}

student_detail.clear()

print(student_detail)
