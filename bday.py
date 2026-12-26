import datetime

bugun = datetime.date.today()
bday = datetime.date(bugun.year, 7,13)

farq=bday-bugun
print(farq)