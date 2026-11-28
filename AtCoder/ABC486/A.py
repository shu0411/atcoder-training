import io
import sys

_INPUT = """\
6
CCABAC

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N = int(input())
S = input()

# 処理
dict_ABC = {"A": "Alpha", "B": "Bravo", "C": "Charlie"}

list_out = []
for s in S:
    list_out.append(dict_ABC[s])

# 出力
print(*list_out)
