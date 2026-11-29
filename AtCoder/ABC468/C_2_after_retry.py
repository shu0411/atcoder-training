import io
import sys

_INPUT = """\
5
5 4 2 1 3
5 1 2 3 4

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

import math

# 入力
N = int(input())
list_P = list(map(int, input().split()))
list_Q = list(map(int, input().split()))

# list_P の順番
list_left_P = [i for i in range(1, N + 1)]
order_P = 0
for i, P in enumerate(list_P):
    cnt = len(list(filter(lambda x: x < P, list_left_P)))
    order_P += cnt * math.factorial(N - i - 1)
    list_left_P.remove(P)


# list_Q の順番
list_left_Q = [i for i in range(1, N + 1)]
order_Q = 0
for i, Q in enumerate(list_Q):
    cnt = len(list(filter(lambda x: x < Q, list_left_Q)))
    order_Q += cnt * math.factorial(N - i - 1)
    list_left_Q.remove(Q)

out = max(order_Q - order_P - 1, 0)

print(out)
