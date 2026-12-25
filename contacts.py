contacts = []

try:
    with open("contacts.txt", "r") as f:
        for line in f:
            line = line.strip()
            if  line:
                 naam, phone = line.split(",")
                 contacts.append({"naam": naam.strip(), "phone": phone.strip()})
except FileNotFoundError:
    pass

while True:
    naam = input("Naam(band karne ke liye 'q'): ").strip()
    if naam in  "q":
        break
    phone = input("Phone number: ")
    contacts.append({"naam": naam,"phone":phone})

with open("contacts.txt", "w") as f:
    for c in contacts:
        f.write(c["naam"] + "," + c["phone"] + "\n")
print("Contacts save ho gaye!")

print("Aapke contacts:")
for c in contacts:
    print(c["naam"], "-", c["phone"])

dhundo = input("kis naam ko dhundhana hai? ").strip()

mila = False
for c in contacts:
    if dhundo.lower() in c["naam"].lower():
        print("Mil gaya:", c["naam"], "-", c["phone"])
        mila = True
if not mila:
    print("Yeh naam nahi mila")

