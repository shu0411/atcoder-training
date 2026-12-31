import io
import sys

_INPUT = """\
2500 400 1 0

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
A, B, X, Y = map(int, input().split())

# 処理
out = A * X + B * Y

# 出力
print(out)
