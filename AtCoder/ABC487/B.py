import io
import sys

_INPUT = """\
100 199

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
A, B = map(int, input().split())

# 処理
if A * 2 > B:
    out = 0
    tmp_sum = 0
    tmp_A = A
    while tmp_sum < B:
        tmp_sum += tmp_A
        out += 1
        tmp_A /= 2
else:
    out = -1

# 出力
print(out)
