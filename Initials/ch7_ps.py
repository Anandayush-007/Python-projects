# Question no:1
number=int(input("Enter the number to find it's multiplication table:"))
for i in range(1,11):
    print(i*number)

# Question no:2
l=["Harry","Soham","Sachin","Rahul"]
for name in l:
    if(name.startswith("S")):
        print(f"Hello {name}")

# Question no:3 
number=int(input("Enter the number to find it's multiplication table:"))
i=1
while(i<=10):
    print(f"{number} x {i}= {number*i}")
    i+=1

# Question no:4
n=int(input("Enter the number to check prime no:"))
for i in range(2,n):
    if(n%2==0):
        print("Number is not prime.")
        break
    else:
        print("Number is prime.")
        break

# Question no:5
n=int(input("Enter the number:"))
i=0
temp=i
while(i<=n):
    temp=temp+i
    i+=1
print("Sum of natural no. upto entered no. is:",temp)

# Question no:6
n=int(input("Enter the number for factorial:"))
p=1
for i in range(1,n+1):
    p=p*i        
print(f"The factorial of {n} is {p}")

# Question no:7
n=int(input("Enter the number:"))
for i in range(1,n+1):
    print(" "* (n-1),end="")
    print("*"* (2*i-1),end="")
    print("")

# Question no:8
n=int(input("Enter the number:"))
for i in range(1,n+1):
    print("*"*i,end="")
    print("")

# Question no:9
n=int(input("Enter the number:"))
for i in range(1,n+1):
    if(i==1 or i==n):
        print("*"*n,end="")
    else:
        print("*",end="")
        print(" "* (n-2),end="")
        print("*",end="")
    print("")

# Question no:10
n=int(input("Enter the number:"))
for i in range(1,11):
    print(f"{n} x {11-i}= {n* (11-i)}")