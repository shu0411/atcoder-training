import io
import sys

_INPUT = """\
40 5
.oooo.o..o...oo.oo..o.oo.oo..o..o..o.oo.

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N, K = map(int, input().split())
S = input()

# 処理
cnt = 0
for i in range(N):
    if S[i] == "o":
        if i - K < 0:
            cnt += 1
        elif S[i - K] == ".":
            cnt += 1

# 出力
print(cnt)
