gap = input("gap kirit")

soz = gap.split()

print("sozlar soni",len(soz))
print("eng uzun soz", max(soz, key=len))