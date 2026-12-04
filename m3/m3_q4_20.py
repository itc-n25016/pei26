def check_num(num):
    a = num[1] # '1'
    b = num[-1] # '9'
    c = len(num) == 919 # 3 == 919 は False
    d = len(num) > 0 # 3 > 0 は True

    if a == b and c and d: # False and False and True は False
        print(a * b)
    elif a == b or c or d: # False or False or True は True
        print(b * 2) # 文字であることに注意！なので「99」がprintされる

num = '919' # 文字列の919
check_num(num)