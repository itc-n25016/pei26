list_date = [1, 9, 9, 1, 2, 7] 

print(max(list_date) >= min(list_date) * 5) # 9 >= 1 * 5 はTrue ※1*5が最初に計算される

month = ''
day = ''
for i in list_date[4:5]: # list_date[4:5]は[2]なので繰り返し回数は1回
    month += str(i) # '2'
for i in list_date[-1:]: # list_data[-1:]は[7]なので繰り返し回数は1回
    day += str(i) # '7'
print(f'{month:0>2}月{day:0>2}日') # フォーマット指定0>2は幅2で右寄せし、空きを0で埋める

list_a = []
for i in list_date: # [1, 9, 9, 1, 2, 7]
    list_a.append(-i) # すべての要素を負の値にして append する
print(list_a) # [-1, -9, -9, -1, -2, -7]

list_b = []
list_c = list_date[::-1] # ノート(28)↓ つまり[7, 2, 1, 9, 9, 1]となる
index = 0
while index < len(list_date):
    list_b.append(list_date[index] + list_c[index])
    index += 1
print(list_b)

total = sum(list_date)
if total != 11 and total != 22 and total != 33 and total != 44:
    while total > 9:
        new_total = 0
        for i in str(total):
            new_total += int(i)
        total = new_total
print(total)