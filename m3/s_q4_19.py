a = [] # 空のリスト。Noneではない
b = '' # 空の文字列。Noneではない
c = 1 == 2 # False。Noneではない

if a is None and b is not None: # False and True は False
    print(a, b)
elif b is None or c is None: # False or False は False
    print(b, c)
elif c is not None and a is not None: # True and True は True
    print(c, a)