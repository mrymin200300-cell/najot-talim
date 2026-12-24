from functools import reduce

products = {"apple": 20000, "bread" : 150000, "banana":60000}

cheap =list(filter(lambda x: x < 100000, products.values()))
sum_cheap=reduce(lambda a,b: a+b, cheap)

print(cheap)
print(sum_cheap)