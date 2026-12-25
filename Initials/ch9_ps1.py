f=open ("poem.txt")
# print(f.read())
content=f.read()
if("Twinkle" in content):
    print("The word twinkle is present")
else:
    print("The word twinkle isn't present")
f.close()