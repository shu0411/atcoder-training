import io
import sys

_INPUT = """\
25 30
19 2
14 7
25 12
10 13
9 14
2 5
16 1
15 6
25 18
9 19
2 12
21 22
8 11
8 9
13 8
15 13
24 9
1 18
12 9
5 1
17 7
7 3
12 20
19 13
7 23
12 1
16 15
20 18
20 10
20 15

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
N, M = map(int, input().split())


# 処理
set_AB = set()
for _ in range(M):
    list_AB = list(map(int, input().split()))
    tuple_AB = tuple(sorted(list_AB))
    set_AB.add(tuple_AB)

out = len(set_AB)

# 出力
print(out)
