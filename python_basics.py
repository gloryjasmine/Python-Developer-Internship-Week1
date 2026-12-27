#Variables and datatypes
name = "Python Intern"
age = 21
height = 5.4
is_learning = True
print("Name:", name)
print("Age:", age)
print("Height:", height)
print("Currently Learning:", is_learning)

#Arithmetic Operations 
a = 20
b = 10
print("\nArithmetic Operations")
print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)

#Conditional Statements 
#IF ELSE Statement 
marks = 85
if marks >= 40:
    print("\nResult: Pass")
else:
    print("\nResult: Fail")
#IF ELIF 
n=-89
if(n>0):
    print("Positive")
elif(n<0):
    print("Negative")
else:
    print("Zero")

#Loops

#for loop
print("\nNumbers from 1 to 5")

for number in range(1, 6):
    print(number)

#while loop 

count = 1
while count <= 5:
    print(count)
    count += 1

#do-while
count = 1
while True:
    print(count)
    count += 1
    if count > 5:
        break

#Functions 

def greet(name):
    return "Hello, " + name + "!"

message = greet("Python Developer")
print("\n", message)
