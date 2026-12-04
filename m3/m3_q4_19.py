list_a = [] # 空のリスト
for x in range(10): #1~9
    if x % 2 == 1: # xが奇数なら
        continue # 以降の処理を飛ばして次の繰り返し
    list_a.append(x) # 偶数が追加される
print(list_a) # [2, 4, 6, 8]
