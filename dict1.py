mera = {"naam":"Raja","Age":26, "City":"Ara"}

print(mera["naam"])
print(mera["Age"])
print(mera["City"])
mera["skill"] = "python"
print(mera)
for key, value in mera.items():
    print(key, ":", value)
