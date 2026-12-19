n = int(input("n ta son kiritin"))

ls=[]

for i in range(n):
    son = int(input("son= "))
    ls.append(son)


if (len(ls) != len(set(ls))):
    for son in ls:
        if ls.count(son)>1:
            print("takroriy son= ",son)
            break

else:
    print("takroriy yoq")
    
