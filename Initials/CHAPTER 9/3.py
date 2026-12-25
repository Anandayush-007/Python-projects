list=["Donkey","Aditya","lalla","nalla"]

with open("lists.txt","r") as f:
    content= f.read()
for word in list:
    content= content.replace(word,"#"*len(word))

with open("lists.txt","w") as f:
    f.write(content)
    