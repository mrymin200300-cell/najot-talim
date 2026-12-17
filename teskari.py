n = int(input("nechta son kiritasiz"))
sonlar= []

for i in range(n):
    son = int(input("sonlarni kirit"))
    sonlar.append(son)

print("teskari", sonlar[::-1])

sonlar.sort()
print("osish",sonlar)

sonlar.reverse()
print("kamayish",sonlar)



