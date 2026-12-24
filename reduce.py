from functools import reduce
royxat = [ "i","love", "coding"]

result=reduce(lambda a,b: a + "" +b, royxat)
print(result)
