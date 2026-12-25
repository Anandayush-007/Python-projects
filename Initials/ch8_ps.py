# Question no:1
def function():
    if(a>b):
        if(a>c):
            print("A is greatest")
    elif(b>c):
            print("B is greatest")
    else:
         print("C is greatest")
a=int(input("Enter the first number:"))
b=int(input("Enter the second number:"))
c=int(input("Enter the third number:"))
function()

# Question no:2
def temp():
    C=((f-32)*(5/9))
    print("the value of temp in celsius scale is:",C)
f=int(input("Enter the value of temp in farenheit scale:"))
temp()

# Question no:3
def sum():
    temp=0
    for i in range(1,n+1):
        temp=temp+i
        i+=1 
    print("Sum upto n natural no is:",temp) 
n=int(input("Enter the number:"))
sum()

# Question no:4
def pattern(n):
    if(n==0):
        return
    print("*"*n)
    pattern(n-1)
n=int(input("Enter the number:"))
pattern(n)

# Question no:5
# 1 inch=2.54 cm
def unit(inch):
    if(inch==1):
        return 1
    else:
        print (inch * 2.54)
inch=int(input("Enter the length in inches:"))
unit(inch)