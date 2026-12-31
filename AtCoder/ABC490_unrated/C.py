import io
import sys

_INPUT = """\
8
#...#.#.
#.###...

"""
sys.stdin = io.StringIO(_INPUT)

#############ここから下をコピペ#############

# 入力
W = int(input())
table_S = [input() for _ in range(2)]

# 処理
dp = [
    [[0, 0] for _ in range(2)] for _ in range(W + 1)
]  # Sijに置いたor置かなかった時の最大のバッジ数

for i in range(1, W + 1):
    for j in range(2):
        # Sijに置いたとき
        if table_S[j][i - 1] == ".":
            dp[i][j][0] = (
                max(dp[i - 1][j][1], dp[i - 1][j - 1][0], dp[i - 1][j - 1][1]) + 1
            )
        # Sijに置かなかったとき
        dp[i][j][1] = max(
            dp[i - 1][j][0], dp[i - 1][j][1], dp[i - 1][j - 1][0], dp[i - 1][j - 1][1]
        )

out = max(dp[W][0][0], dp[W][0][1], dp[W][1][0], dp[W][1][1])

# 出力
print(out)
