son = int(input("3 xonali son kirit"))

a = son // 100
b = (son // 10) %10
c = son % 10

teskari = c*100+b*10 + c

print(teskari)
print(a+b+c)