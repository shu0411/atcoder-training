import io
import sys

_INPUT = """\
5 1
1 2

"""
sys.stdin = io.StringIO(_INPUT)

# 公式解説を見て解きなおしたもの
#############ここから下をコピペ#############

# 入力
N, M = map(int, input().split())

# 処理
is_all_win_A = True
is_all_win_B = True
set_all_A = {i for i in range(1, N + 1)}  # Aが負けたときに全勝したプレイヤー
set_all_B = {i for i in range(1, N + 1)}  # Bが負けたときに全勝したプレイヤー
A1, B1 = map(int, input().split())
for i in range(M - 1):
    set_AB = set(map(int, input().split()))

    # 全勝判定
    if A1 not in set_AB:
        is_all_win_A = False
        set_all_A &= set_AB

    if B1 not in set_AB:
        is_all_win_B = False
        set_all_B &= set_AB

# 解答判定
out = 0

if is_all_win_A and is_all_win_B:
    out = (N - 1) * 2 - 1
elif is_all_win_A or is_all_win_B:
    out = N - 1
else:
    out = len(set_all_A) + len(set_all_B)

    # ABの重複を除外
    if A1 in set_all_B or B1 in set_all_A:
        out -= 1

# 出力
print(out)
