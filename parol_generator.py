import random
import string

belgilar = string.ascii_letters+string.digits
parol = ""

for i in range(8):
    parol += random.choice(belgilar)

print(parol)