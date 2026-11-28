import io
import sys

_INPUT = """\
1 4
1
1 2
2 1
1 2
2 1

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N, M = map(int, input().split())
list_A = list(map(int, input().split()))

# 処理
for _ in range(M):
    X, Y = map(int, input().split())
    list_A.remove(X)
    list_A.append(Y)

list_A.sort()

# 出力
print(*list_A)
