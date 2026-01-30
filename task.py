#input data from user and split into multiple variables

x , y , z = input("enter numbers:").split()
print("first number is", x)
print("second number is", y) 
print("third number is", z)


#datatype of input value

a = 1 / 1.2 / "Hello World" / 2 + 3j / True / [1,2,3] / (1,2,3)  / {1,2,3}/ {'a':1,'b':2}
print("datatype of" ,a , "is" , type(a))
#Ans : int / float / str / complex / bool / list / tuple / set / dict
 

b = input("Enter any value:")
print("datatype of" ,b , "is" , type(b))   #always b takes datatype as string 
#Ans : str  


a = { 1,2,3,4,1}
print(a)
#Ans : {1, 2, 3, 4}  (set datatype does not allow duplicate values)


a = "Welcome to Nepal"
print(a[-1])  #prints last character of string



a = {1 : "hello" , 2 : "world" , "Three": 3}
print(a["Three"])             #print value of key "Three"
print(a.get(2))               #print value of key 2



s = "Hello"
for i in s:
    if i == "l":
        continue          #skip the iteration when i is 'l'
    print(i)


s = "Hello"
for i in s:
    if i == "l":
        break          #stop the iteration when i is 'l'
    print(i)


#Fibonacci series
# 0 1 1 2 3 5 8 13
a = int(input("Enter number of terms for fibonacci series:"))

def fibo(n):
    if n == 0 :
        return 0
    elif n == 1:
        return 1   
    else:
        return fibo(n-1) + fibo(n-2)

print("Fibonacci series is :")
for i in range(a):
    print(fibo(i), end=" ")


# *args and *kwargs
def func(*args):
    for arg in args:
        print(arg)

func(1, 2, 3, "Hello", [1,2,3])

def funcc(**kwargs):
    for key, value in kwargs.items():
        print(f"{key} : {value}")

funcc(name = "Ram" , age = 20 , country = "Nepal")


#OOP - class and object
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius

s1 = Circle(5)
print("Area of circle is", s1.area())

#file handling
f = open('abcd.txt','w')
f.write("Hello World!")
f.close()


#open file and check its properties
f = open('abcd.txt',mode='r',encoding='utf-8')
print("file name is ",f.name)
print("file mode is ",f.mode)
print("file encoding is ",f.encoding)
print("file closed or not ",f.closed)
f.close()
print("file closed or not ",f.closed)


#check if file exists and then open, write and close it
import os
filename = input("Enter the filename:")
if os.path.isfile(filename):
    print("File exists")
    f = open(filename, 'w')
    f.write("Hello World!")
    f.close()
    print("File opened,written and closed successfully.")
else:
    print("File does not exist")

f1 = open("abcd.txt", "r")
f2 = open("xyz.txt", "w")

for text in f1:
    f2.write(text)

f1.close()
f2.close()


#change file names in a folder
import os 
a = input("enter the file path:")

a = a.replace("\\" , "/")

def change_filename():
    i = 1
    for filename in os.listdir(a):
        old_name = a+filename
        new_name = a+"changed"+str(i)+".jpg"
        os.rename(old_name , new_name)
        i += 1

change_filename()
print("File names changed successfully")

#right angled triangle pattern
n = int(input("enter number of rows:"))
for i in range(n):
    for j in range(i+1):
        print("*", end=" ")
    print()

#inverted right angled triangle pattern
n = int(input("enter number of rows:"))
for i in range(n):
    for j in range(i, n):
        print("*", end=" ")
    print()

#inverted pyramid pattern
n = int(input("enter number of rows:"))
for i in range(n):
    for j in range(i):
        print(" ", end="")
    for j in range(2*(n-i)-1):
        print("*" , end = "")
    print()

#pyramid pattern
n = int(input("enter number of rows:"))
for i in range(n):
    for j in range(n-i-1):
        print(" ", end="")
    for j in range(i+1):
        print("*" , end =" ")
    print()