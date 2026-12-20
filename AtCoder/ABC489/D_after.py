import io
import sys

_INPUT = """\
9
6 3 5 7 2 4 4 7 3

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

from collections import deque

# 入力
N = int(input())
list_A = [0] + list(map(int, input().split()))

# 処理
dict_present = {i: 0 for i in range(N + 1)}
for i, A in enumerate(list_A):
    dict_present[A] += 1

out = N

queue_not_wished_present = deque()
for present, cnt in dict_present.items():
    if cnt == 0:
        queue_not_wished_present.append(present)

while len(queue_not_wished_present) > 0:
    not_wished_present = queue_not_wished_present.popleft()
    out -= 1

    # 希望されていないプレゼントの持参者は自分のをもらう
    # その人の希望を除いて考える
    wished_present = list_A[not_wished_present]
    dict_present[wished_present] -= 1
    if dict_present[wished_present] == 0:
        queue_not_wished_present.append(wished_present)

# 出力
print(out)
