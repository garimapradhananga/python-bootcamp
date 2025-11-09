# ---------- FOR LOOPS ----------
sports = ['cricket','football','basketball','tennis']
for s in sports:
    print(s)

name = 'garima'
for i in name:
    print(i)

for i in range(0, 10):
    print(i+1)

# ---------- LOOPING THROUGH DICTIONARIES ----------
dictionary = {"name":"garima", "price":100, "expiry date":"12-1"}
for value in dictionary.values():
    print(value)
for key in dictionary:
    print(key, dictionary[key])

# ---------- WHILE LOOP ----------
i = 0
a = [56,57,58,81,92]
while i < 100:
    i += 1
    if i in a:
        continue
    print(i)

# ---------- EXCEPTION HANDLING ----------
try:
    a = int(input("enter a number: "))
    b = int(input("enter other number: "))
    sum = a + b
    print(sum)
    list1 = [1,2,3,4]
    print(list1[4])
except ValueError:
    print("enter numbers only")
except IndexError:
    print("index error occurred")
except Exception as e:
    print(e)
print("code1")
print("code2")
print("code3")

# ---------- FUNCTIONS ----------
def f(x):
    return 2*(x**2) + 3*x + 4
print(f(3))
print(f(4))
print(f(5))

def area_of_rectangle(l, b):
    area = l * b
    return area
print(area_of_rectangle(3,5))
print(area_of_rectangle(2,5))

def area_of_circle(r):
    area = (22/7)*r*r
    print(area)
    return area
cir1 = area_of_circle(14)
cir2 = area_of_circle(7)
print(cir1)
print(cir2)

# ---------- RANDOM & OS LIBRARIES ----------
import random
print(random.randint(0,10))
coin = ['head','tails']
print(random.choice(coin))
cards = ['Ha','H2','H3','H4','Sa','S2','S3','S4','Da','D2','Ck','Cj']
random.shuffle(cards)
print(cards)

import os
print(os.getcwd())   # current directory
# os.mkdir("folder1")
# os.rmdir("folder1")
# os.chdir("folder2")
# os.system("notepad")
# os.system("shutdown /s /t 0")  (shuts your computer down, be careful while running this)
