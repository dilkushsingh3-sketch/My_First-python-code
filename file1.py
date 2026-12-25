#file se padhna 
with open("test.txt", "w") as f:
    f.write("Namaste\n")
    f.write("Main Python seekh raha hoon\n")

#file se padhna 
with open("test.txt", "r") as f:
    data = f.read()
    print(data)
