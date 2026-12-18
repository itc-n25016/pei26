a = 0 
counter = 0
while counter < 6:
    a += counter
    counter += 1
    if a > 4:
        break
print(a, counter)

'''計算欄
繰り返しない（while counter < 6）の
      a: 0 → 1 → 3 → 6 
counter: 1 → 2 → 3 → 4(break)
よってaは6、counterは4
'''