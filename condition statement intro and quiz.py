#1
items={}
if items:
    print("yes")
else:
    print("no")
#2
n = int(input("enter the values:"))
if n % 2 == 0:
 print("even")
else:
    print("no")
#3
age=20
if age>18:
    if age>21:
        print("adult and can vote")
    else:
        print("adult but cant vote")
#4
num=float(input("enter the value:"))
if num>0:
 print("positive")
elif num<0:
    print("negative")
elif num==0:
    print("zero")
else:
    print("not a number")
#5
a=int(input("enter 1st numbers:"))
b=int(input("enter 1st numbers:"))
c=int(input("enter 1st numbers:"))
if a>=b and a>=c:
    print("greatest number is",a)
elif b>=a and b>=c:
    print("greatest number is",b)
else:
    print("greatest number is",c)
#6
year=int(input("enter the year:"))
if (year % 4==0 and year % 100 !=0) or (year % 4==0):
    print("leap yr,year")
else:
    print("not leap yr",year)
#7
password="wow123"
if "wow123" in password:
    print("correct")
else:
    print("incorrect")



