colors = '赤:青:黄'
parts = colors.split(':')
number = len(colors) # 5
print(parts[1] + number * parts[2]) # 青黄黄黄黄

'''ノート
split()メソッドについて
引数に指定した文字（今回は：）で分解し、それぞれリストに格納する。

len()関数について
文字列の長さを取得する

文字列操作の+(連結)、*も押させておきましょう
'''