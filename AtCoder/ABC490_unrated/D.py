import io
import sys

_INPUT = """\
8 11 9
2 3 5 4 6 1 7 3
1 2 6
2 3 6
3 8 6
1 4 1
4 8 2
1 5 3
5 6 4
6 8 4
2 7 8
7 8 5
4 6 6

"""
sys.stdin = io.StringIO(_INPUT)

# Pの組み合わせは全部試しても512通り。
# それぞれでBFS
#############ここから下をコピペ#############
from collections import deque

# 入力
N, M, Y = map(int, input().split())
list_P = list(map(int, input().split()))
dict_node = {i: [] for i in range(1, N + 1)}
for _ in range(M):
    U, V, C = map(int, input().split())
    dict_node[U].append((V, C))
    dict_node[V].append((U, C))


# 処理
# 買えるシールの組み合わせ
valid_bin_i = []
for i in range(1, 2**8 + 1):
    bin_i = bin(i)[2:].zfill(8)
    tmp_cost = sum([int(bin_i[j]) * list_P[j] for j in range(8)])
    if tmp_cost <= Y:
        valid_bin_i.append("0" + bin_i)

min_time = float("inf")
for bin_i in valid_bin_i:
    list_node_time = [float("inf") for _ in range(N + 1)]
    list_node_time[1] = 0

    queue = deque([(1, 0)])
    while queue:
        now_node, now_time = queue.popleft()
        list_node_time[now_node] = now_time
        if now_node == N:
            break
        for next_node, color in dict_node[now_node]:
            if bin_i[color] == "1" and list_node_time[next_node] == float("inf"):
                queue.append((next_node, now_time + 1))

    min_time = min(min_time, list_node_time[N])

if min_time == float("inf"):
    min_time = -1

# 出力
print(min_time)
