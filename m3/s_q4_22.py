name_a = 'ant'
name_b = 'Attention please'
strs = ''
for b in name_b: # name_bの各文字をbに代入して繰り返す
    if name_a.find(b) >= 0: # bが格納されている文字がname_aにある場合
        strs += b # その文字を加えている
print(strs)

'''ノート
findメソッドは、指定した文字列が見つかった場合はその位置（インデックス）を返し、見つからなかった場合は-1を使用
今回のコードでは、bがname_aに含まれていればfindの戻り値が0以上になるため、if文の条件がTrueになりstrs += bが実行される

ttntna
'''