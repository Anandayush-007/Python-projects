# Question 1:
a=input("Enter your name:")
print(f" Good Afternoon , {a}")

# Question 2:
letter=''' Dear <|NAME|>,
         You are selected!
          <|DATE|>'''

NAME=input("Enter your name:")
DATE=input("Enter date:")
print(letter.replace("<|NAME|>",NAME).replace("<|DATE|>",DATE))

# Question 3:
line= "Dear Harry, This  Python Course is nice. Thanks!"
print(line.find("  "))

# Question 4:
line= "Dear Harry, This  Python Course is nice. Thanks!"
print(line.replace("  "," "))