import io
import sys

_INPUT = """\
2
6 9
1 2 10
1 3 10
2 3 20
2 4 40
2 5 30
3 5 30
3 6 50
4 5 50
5 6 50
4 6
1 3 1
3 4 1
2 3 1
1 2 1
2 4 1
1 4 1

"""
sys.stdin = io.StringIO(_INPUT)

# DFS
# 次に進む条件：１つ前の点以外かつ１つ前のコストより大
# 進めるノードがなくなったら終了
#############ここから下をコピペ#############

import sys

sys.setrecursionlimit(2 * 10**5)

# 入力
T = int(input())


# 関数
def dfs(now_node, total_cost, before_cost, before_node):
    max_total_cost = total_cost
    for c, v in dict_cost_edge[now_node]:
        if v == before_node:
            continue
        if c <= before_cost:
            continue

        tmp_total_cost = dfs(v, total_cost + c, c, now_node)
        max_total_cost = max(max_total_cost, tmp_total_cost)

    return max_total_cost


# 処理
for _ in range(T):
    N, M = map(int, input().split())
    dict_cost_edge = {i: [] for i in range(1, N + 1)}

    for _ in range(M):
        U, V, C = map(int, input().split())
        dict_cost_edge[U].append((C, V))
        dict_cost_edge[V].append((C, U))

    out = 0
    for i in range(1, N + 1):
        out = max(out, dfs(i, 0, 0, -1))

    # 出力
    print(out)
