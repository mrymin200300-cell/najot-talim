n = int(input("nechta son kiritasiz"))
sonlar = []
juflar= []
for i in range(n):
    son=(int(input("sonlarni kirit")))
    sonlar.append(son)

    if son % 2 == 0:
        juflar.append(son)


print("juftlar royxati", len(juflar))
print("juflar ", juflar)

if len(juflar)>0:
    orta = sum(juflar)/len(juflar)
    print("orta", orta)

else:
    print("juflar yoq")