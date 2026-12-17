talabalar = [("ali", 85), ("vali", 92), ("aziza", 78)]

ism = []
ball=[]

for ism,ball in talabalar:
    print(ism, ball)


max_talaba_index = ball.index(max(ball))
print("eng abaland olgan talaba",ism[max_talaba_index])


    