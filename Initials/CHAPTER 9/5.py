with open("log.txt","r") as f:
    content=f.readlines()

lineno=1
for line in content:
    if ("python" in line):
        print(f"Word python found in line no:{lineno}")
        break
    lineno+=1

else:
    print("Word not found!!!!")