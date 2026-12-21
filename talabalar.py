talabalar = [("ali", 85), ("vali", 92), ("aziza", 78)]
ism = []
ball = []
for talaba_ismi, talaba_balli in talabalar:
    ism.append(talaba_ismi)
    ball.append(talaba_balli)

max_talaba_index=ball.index(max(ball))

print("Eng baland ball olgan talaba:", ism[max_talaba_index])
print("Uning bali:", ball[max_talaba_index])