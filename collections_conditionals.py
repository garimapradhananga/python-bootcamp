# ---------- SET OPERATIONS ----------
numbers = {12,7,7,7,54,5,3,3,6}
print(numbers)

my_list = {1,1,1,2,2,2,3,3,3,4,4,4,4}
print(list(set(my_list)))

sports = ['baseball','football','basketball','volleyball']
print(list(set(sports)))

# ---------- DICTIONARIES ----------
dictionary = {"apple":"a red fruit", "orange": "an orange fruit"}
print(dictionary["orange"])

student1 = {"name":"garima","grade":12,"address":"bhaktapur","subjects":["math","physics","chemistry"]}
print(student1["subjects"])

student1["phone"] = "9862566535"
print(student1)

address = student1.pop("address")
print(student1)
print(address)

student1["grade"] = "bachelor"
print(student1)
print(list(student1.keys()))

# ---------- BOOLEAN OPERATIONS ----------
a = True + 2
print(a)

# ---------- STRING METHODS ----------
name = 'gAriMa'
print(name.capitalize())
print(name.upper())
print(name.lower())

# ---------- DICTIONARY MERGE (PYTHON 3.9+) ----------
dict1 = {"name":"garima"}
dict2 = {"grade":12}
dictionary = dict1 | dict2
print(dictionary)

# ---------- LIST EXTEND ----------
list1 = [1,2,3,4,5,6]
list2 = [7,8,9,10]
list1.extend(list2)
print(list1)

# ---------- COMPARISON OPERATORS ----------
print(5>6)
print(5<6)
print(5==6)
print(5!=6)

# ---------- CONDITIONAL STATEMENTS ----------
age = 18
if age > 18:
    print("you can vote")
elif age == 18:
    print("you need to create a voter id to vote")
else:
    print("you cant vote")

# ---------- SIMPLE CALCULATOR ----------
a = float(input("enter a number: "))
b = float(input("enter another number: "))
op = str(input("enter an operator: "))

if op == '+' or op == 'add':
    print("the sum is:", a + b)
elif op == '-' or op == 'subtract':
    print("the difference is:", a - b)
elif op == '*' or op == 'multiply':
    print("the product is:", a * b)
elif op == '/' or op == 'divide':
    if b == 0:
        print("undefined")
    else:
        print("the division is:", a / b)
else:
    print("invalid option")

a = [1,2,3,4,5,6,7]
print(8 in a)
