while True:
    try:
        
        n = input("raqamizgizni kiriting")


        if len(n) != 9:
            print("9ta raqam pls")
            continue     

        print("raqam qabul qilindi") 
        break
    except ValueError:
        print("notogri raqam")
        