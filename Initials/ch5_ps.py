# Question no:1
dict={
    "naam":"Name",
    "umr":"Age",
    "pata":"Address",
    "kam":"Work",
    "khaana":"Food"}
word=input("Enter the word in Hindi: ")
print(dict[word])

# Question no:2
s=set()
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))
n=input("Enter the numbers: ")
s.add(int(n))

print("The unique numbers are: ",s)

# Question no:3
s=set()
s.add(18)
s.add("18")
print(s)

# Question no:4
s=set()
s.add(20)
s.add(20.0)
s.add("20")
print(len(s))

# Question no:5
s={}
print(type(s))

# Question no:6
d={}
name=input("Enter your name: ")
lang=input("Enter your language: ")
d.update({name:lang})
name=input("Enter your name: ")
lang=input("Enter your language: ")
d.update({name:lang})
name=input("Enter your name: ")
lang=input("Enter your language: ")
d.update({name:lang})
name=input("Enter your name: ")
lang=input("Enter your language: ")
d.update({name:lang})

print(d)
print(type(d))

# Question no:7
s={8,7,12,"Harry",[1,2]}
print(s)
# cannot add list to set because list is mutable and
#  set only accepts immutable data types like int,float,string,tuple etc.