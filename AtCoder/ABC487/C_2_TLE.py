import io
import sys

_INPUT = """\
3
7 5 1
6 5 1
8 3 3

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

from collections import deque

# 入力
N = int(input())
table_A = [list(map(int, input().split())) for _ in range(N)]


# def
def get_table_value(pos):
    return table_A[pos[0]][pos[1]]


def is_movable(next_pos, now_pos):
    if next_pos[0] < 0 or next_pos[0] >= N:
        return False

    if next_pos[1] < 0 or next_pos[1] >= N:
        return False

    if (now_pos[0] + now_pos[1]) % 2 == 0:
        return get_table_value(next_pos) < get_table_value(now_pos)
    else:
        return get_table_value(next_pos) > get_table_value(now_pos)


# 処理
list_direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]
list_movable = [[[[False] * 4] for _ in range(N)] for _ in range(N)]

for i in range(N):
    for j in range(N):
        now = table_A[i][j]
        tmp_movable = []
        for dir_id, direction in enumerate(list_direction):
            next_pos = (i + direction[0], j + direction[1])
            tmp_movable.append(is_movable(next_pos, (i, j)))
        list_movable[i][j] = tmp_movable.copy()


first_table_visited = [[False] * N for _ in range(N)]
list_queue = deque([[(0, 0), 0, first_table_visited]])

while len(list_queue) > 0:
    now, turn, table_visited = list_queue.popleft()
    table_visited[now[0]][now[1]] = True
    turn += 1

    if now == (N - 1, N - 1):
        break

    for dir_id, direction in enumerate(list_direction):

        if list_movable[now[0]][now[1]][dir_id]:
            next = (now[0] + direction[0], now[1] + direction[1])
            if not table_visited[next[0]][next[1]]:
                list_queue.append([next, turn, table_visited])
else:
    turn = -1

# 出力
print(turn)
