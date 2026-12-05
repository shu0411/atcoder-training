import io
import sys

_INPUT = """\
3
7 4 1
6 5 1
8 3 3

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

from collections import deque

# 入力
N = int(input())
table_A = [list(map(int, input().split())) for _ in range(N)]


# 処理
list_direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]

first_table_visited = [[False] * N for _ in range(N)]
list_queue = deque([[(0, 0), 0, first_table_visited]])


# def
def get_table_value(table, pos):
    return table[pos[0]][pos[1]]


def is_reachable(next_pos, now_pos):
    if next_pos[0] < 0 or next_pos[0] >= N:
        return False

    if next_pos[1] < 0 or next_pos[1] >= N:
        return False

    if get_table_value(table_visited, next_pos):
        return False

    if turn % 2 == 1:
        return get_table_value(table_A, next_pos) < get_table_value(table_A, now_pos)
    else:
        return get_table_value(table_A, next_pos) > get_table_value(table_A, now_pos)


while len(list_queue) > 0:
    now, turn, table_visited = list_queue.popleft()
    table_visited[now[0]][now[1]] = True
    turn += 1

    if now == (N - 1, N - 1):
        break

    for direction in list_direction:
        next = (now[0] + direction[0], now[1] + direction[1])

        if is_reachable(next, now):
            list_queue.append([next, turn, table_visited])
else:
    turn = -1

# 出力
print(turn)
