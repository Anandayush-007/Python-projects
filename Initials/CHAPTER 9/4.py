with open("log.txt","r") as f:
    content=f.read()
    if("python" in content):
        print("Word mil gya!!!")
    else:
        print("Word nhi mila!!!")

