def guna(a , b):
    return a * b

def bhaga(a , b):
    if b == 0:
        return "0 se bhaag naho sakta!"
    return a / b

def jod(a,b):
    return a + b

def ghata(a,b):
    return a-b

while True:
    try:
        a = int(input("ek number: "))
        break

    except ValueError:
        print("sirf number daalo!")

while True:
    try:
        b =int(input("dusra number do:"))
        break
    except ValueError:
        print("Srif number daalo!")

choice = int(input("1 = jod,2 = ghata,3 = guna,4 = bhaga: "))

if choice == 1:
    print(jod(a,b))

elif choice == 2:
    print(ghata(a,b))

elif choice == 3:
    print(guna(a,b))

elif choice == 4:
    print(bhaga(a,b))
else:
    print("Galta choice! 1 se 4 ke beech chuno.")
