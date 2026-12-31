import io
import sys

_INPUT = """\
5
1 2 1 2 3
2 1 3 1 2

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N = int(input())
list_A = list(map(int, input().split()))
list_B = list(map(int, input().split()))

# 処理
out = 0
for i in range(1, N + 1):
    tmp_cnt = 0
    for j, A in enumerate(list_A):
        if list_B[j - i] == A:
            tmp_cnt += 1
    out = max(out, tmp_cnt)

# 出力
print(out)
