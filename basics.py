# ---------- VARIABLES & BASIC OPERATIONS ----------
a = 5
name = "garima"
print(a)
a = a + 3
print(a)

# ---------- MULTI-LINE COMMENT EXAMPLE ----------
"""
this
is
multiline
comments
"""

# ---------- USER INPUT & BASIC ARITHMETIC ----------
num1 = float(input("enter the first number: "))
num2 = float(input("enter the second number: "))

addition = num1 + num2
subtraction = num1 - num2
multiplication = num1 * num2
division = num1 / num2

print(f"The sum of {num1} & {num2} is {addition}\n")
print(f"The difference of {num1} & {num2} is {subtraction}")
print(f"The division of {num1} & {num2} is {division}")
print(f"The product of {num1} & {num2} is {multiplication}")

# ---------- STRING CONCATENATION ----------
fname = "garima"
lname = "pradhananga"
fullname = fname + lname
print(fullname)

# ---------- PRINTING WITH MULTIPLE METHODS ----------
print("the sum of ", num1, "and", num2, "is", addition)
print(f"the sum of {num1} and {num2} is {addition}")

# ---------- LIST OPERATIONS ----------
fruits = ['apples', 'banana', 'mango', 'grapes', 'watermelon', 'avocado', 'pineapple', [1,2,3,4]]
newlist = fruits[0:4]

print(fruits[:4])
print(fruits[4:])
print(fruits[::-1])
print(newlist)
print(fruits[-1])
print(len(fruits))

fruits[-1] = 'oranges'
print(fruits)

my_fruit = fruits.pop()
print(my_fruit)

fruits.append('strawberries')
print(fruits)

fruits.insert(1, 'blueberries')
print(fruits)

print(fruits.index('avocado'))

fruits.remove('blueberries')
print(fruits)