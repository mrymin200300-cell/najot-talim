def qollash(f, royxat):
    result = []
    for i in royxat:
        result.append(f(i))

    return result

print(qollash(abs,[-2,3]))
