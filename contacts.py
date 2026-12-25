contacts = []

while True:
    naam = input("Naam(band karne ke liye 'q'): ")
    if naam == "q":
        break
    phone = input("Phone number: ")
    contacts.append({"naam": naam,"phone":phone})
print("Aapke contacts:")
for c in contacts:
    print(c["naam"], "-", c["phone"])
dhundo = input("kis naam ko dhundhana hai? ")

mila = False
for c in contacts:
    if c["naam"].lower() == dhundo.lower():
        print("Mil gaya:", c["naam"], "-", c["phone"])
        mila = True
if not mila:
    print("Yeh naam nahi mila")

