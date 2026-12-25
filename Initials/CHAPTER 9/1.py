with open ("poems.txt") as f:
    content=f.read()
    if ("Twinkle" in content):
        print(content)
    else:
        print("NOT FOUND ERROR!!!")