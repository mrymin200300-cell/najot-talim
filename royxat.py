son = [10,15,20]
try:
    n=int(input("index kirit"))
    print(son[n])

except ValueError:
    print("faqat son kirit")

except IndexError:
    print("mavjud bolmagan index")

finally:
    print("tekshiruv tugadi")