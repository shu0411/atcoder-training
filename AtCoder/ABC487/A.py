import io
import sys

_INPUT = """\
67 167

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
A, B = map(int, input().split())

# 処理
if A * 2.54 > B:
    out = "A"
else:
    out = "B"

# 出力
print(out)
