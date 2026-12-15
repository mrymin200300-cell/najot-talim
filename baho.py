ball = int(input("1 dan 100 gacha ballingizni kiriting"))

if ball >= 90 and ball <= 100:
    print("5 well done bruh")

elif ball >=70 and ball < 90:
    print("4 not bad")

elif ball >= 50 and ball < 70:
    print("3 bad")

elif ball < 50 and ball >=0:
    print("2 bad study hard")

if ball < 0 or ball > 100:
    print("error")
