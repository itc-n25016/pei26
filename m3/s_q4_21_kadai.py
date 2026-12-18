num = 1
total = 0

while num <= 21:
    if num % 2 == 1:
        total += num
    num += 1

print("1から21までの奇数の合計は", total, "です")