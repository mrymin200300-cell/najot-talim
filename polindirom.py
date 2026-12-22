def polindrom(s):
    for i in range (len(s)//2):
        if s[0] == s['\0']:
            return True
        else:
            return False

print(polindrom("qoq"))