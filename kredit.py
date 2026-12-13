summa= int(input("kredit summasini kirit"))
oylar = int(input("oylar sonini kiriting"))
yillik_foiz = int(input("yillik foiz kiririt"))

oylik_tolov = (summa + summa * yillik_foiz / 100) / oylar 

print(f"summangiz {summa}, oylaringiz soni{oylar}, yillik foiz {yillik_foiz},   OYLIK TOLOVINGIZ {oylik_tolov}")