import io
import sys

_INPUT = """\
17

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N = int(input())

# 処理
out = 24 - N

# 出力
print(out)
