"""num1 = int(input("Enter a number: "))
num2 = int(input("Enter a number: "))
sum1 = 0
sum2 = 0

for i in range(1, num1):
    if num1 % i == 0:
        sum1 = sum1 + i
for i in range(1, num2):
    if num2 % i == 0:
        sum2 = sum2 + i

if sum1 * num2 == sum2 * num1:
    print("Friendly Pair")
else:
    print("Not Friendly Pair")"""


#birth year calculation

birth = int(input("enter your age :"))
current = int(input("enter your current age :"))
if current >=birth:
    age = current - birth
else:
    age = current + 100 - birth
    print(age)

#fibonaccci series

n = int(input("enter a number :"))
a = 0
b = 1
for i in range (n):
    print(a,end=" ")
    c = a+b
    a = b
    b = c

#

x= int(input("enter a number :"))

if(20 % 5 == 2, x):
    print(row) 