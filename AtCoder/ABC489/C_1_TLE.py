import io
import sys

_INPUT = """\
3 4
1 3
2 6
5 8
3 5
2 4
1 8
8 9

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

import bisect

# 入力
N, Q = map(int, input().split())
list_LR = [tuple(map(int, input().split())) for _ in range(N)]

# 処理

dict_start = {0: 0}  # iまでに始まっている予約数
now_start = 0

list_LR_sorted_by_L = sorted(list_LR, key=lambda x: x[0])
for L, R in list_LR_sorted_by_L:
    now_start += 1
    dict_start[L] = now_start

dict_end = {0: 0}  # iまでに終わっている予約数
now_end = 0

list_LR_sorted_by_R = sorted(list_LR, key=lambda x: x[1])
for L, R in list_LR_sorted_by_R:
    now_end += 1
    dict_end[R] = now_end

for _ in range(Q):
    S, E = map(int, input().split())

    # Eより前に始まっている予約数
    list_key_start = list(dict_start.keys())
    start_pos = bisect.bisect_left(list_key_start, E)
    start_key = list_key_start[start_pos - 1]

    start_cnt = dict_start[start_key]

    # Sより前に終わっている予約数
    list_key_end = list(dict_end.keys())
    end_pos = bisect.bisect_right(list_key_end, S)
    end_key = list_key_end[end_pos - 1]

    end_cnt = dict_end[end_key]

    out = N - (start_cnt - end_cnt)

    # 出力
    print(out)
