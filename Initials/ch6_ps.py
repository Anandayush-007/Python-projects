# Question no:1
a=int(input("Enter the first number :"))
b=int(input("Enter the second number :"))
c=int(input("Enter the third number :"))
d=int(input("Enter the fourth number :"))

if(a>b)and(a>c)and(a>d):
    print("The greatest number is :",a)
elif(b>a)and(b>c)and(b>d):
    print("The greatest number is :",b)
elif(c>a)and(c>b)and(c>d):
    print("The greatest number is :",c)
else:
    print("The greatest number is :",d)

# Question no:2
a=int(input("Enter the first subject marks :"))
b=int(input("Enter the second subject marks :"))
c=int(input("Enter the third subject marks :"))

t=(a+b+c)/3

if(t>=40)and(a>=33)and(b>=33)and(c>=33):
    print("You are passed the exam with percentage :",t)
else:
    print("You are failed the exam with percentage :",t)

# Question no:3
p1="make a lot of money"
p2="buy now"
p3="click this"
p4="subscribe this"
p5="buy this"
comments=input("Enter your comment: ")

if(p1 in comments and p2 in comments and p3 in comments and p4 in comments and p5 in comments):
    print("This comment is spam.")
else:
    print("This comment is not spam.")

# Question no:4
username=input("Enter your username here:")
count=len(username)
# No. of characters in username

if(count<10):
    print("The entered username is less than 10 characters.")
elif(count==10):
    print("The entered username is equal to 10 characters.")
else:
    print("The entered username is greater than 10 characters.")

# Question no:5
list=["Anand","Harry","Rohan","Piyush","Akarsh"]
username=input("Enter your name:")
if(username in list):
    print("Your name is in the list.")
else:
    print("Your name is not present in the list.")

# Question no:6
marks=int(input("Enter your marks of subject1:"))
marks=int(input("Enter your marks of subject2:"))
marks=int(input("Enter your marks of subject3:"))
marks=int(input("Enter your marks of subject4:"))
marks=int(input("Enter your marks of subject5:"))
grade=(marks/5)
print("Your grade marks are:",grade)
if(grade>=90)and(grade<=100):
    print("You got excellent grade.")
elif(grade>=80)and(grade<=90):
    print("You got A grade.")
elif(grade>=70)and(grade<=80):
    print("You got B grade.")
elif(grade>=60)and(grade<=70):
    print("You got C grade.")
elif(grade>=50)and(grade<=60):
    print("You got D grade.")
else:
    print("You failed.")

# Question no:7
post=input("Enter the post:")
if("Anand".lower() in post.lower()):
    print("This post is talking about anand.")
else:
    print("This post is not talking about anand.")