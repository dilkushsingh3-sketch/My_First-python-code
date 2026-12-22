kaam = []

while True:
    naya = input("Naya kaam likho (band karne ke liye 'q'): ")
    if naya == "q":
        break
    kaam.append(naya)

print("Aapke kaam:")
for i, k in enumerate(kaam, 1):
    print(i, ".", k)

hatao = int(input("Kaunsa number hataana hai? "))kaam = []

while True:
    naya = input("Naya kaam likho (band karne ke liye 'q'): ")
    if naya == "q":
        break
    kaam.append(naya)

print("Aapke kaam:")
for i, k in enumerate(kaam, 1):
    print(i, ".", k)

hatao = int(input("Kaunsa number hataana hai? "))

if 1 <= hatao <= len(kaam):
    kaam.pop(hatao - 1)
else:
    print("Galtal number!")

print("Naya list:")
for i, k in enumerate(kaam, 1):
    print(i, ".", k)
