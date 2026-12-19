soz1 = (input("soz1= ")).lower()
soz2 = (input("soz2= ")).lower()



ls1 = soz1.split()
ls2 = soz2.split()

result = set(ls1)^set(ls2)
print("faqat bitta gapda uchragani", sorted(result))