#必修一p44
money = 0
year = 10
while year > 0:
    money = money + 20000
    money = money / 1.037
    year = year - 1
print(money,"元")