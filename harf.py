matn = "maryam"

d = {}

for harf in matn:
    if harf in d:
        d[harf] +=1
    else:
        d[harf] = 1

print(d)