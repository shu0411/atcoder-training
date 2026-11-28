import io
import sys

_INPUT = """\
3
10 1
10 1
2 1

"""
sys.stdin = io.StringIO(_INPUT)

# N-1番目までDPで、消費体力の最小を求める。
# 1つ目の添え字：モンスターの順番、2つ目の添え字：プレイヤーレベル
# 例）i=50のとき、49回目までではMAXでレベル50→レベル51まで調べれば十分
# 以下２つの最小をとる。
# 1)その回で戦わずレベル・消費体力そのまま
# 2)（レベルが敵レベル以上の時のみ）その回で戦ってレベル＋１・消費体力追加
# 6000回目まで求めたい＝MAXレベル6001
#############ここから下をコピペ#############

# 入力
N = int(input())

# 処理
dp = [[float("inf")] * (N + 2) for _ in range(N + 1)]
dp[0][1] = 0

for i in range(1, N):
    L, P = map(int, input().split())

    for j in range(i + 2):
        tmp_val = dp[i - 1][j]
        if j - 1 >= L:
            tmp_val = min(tmp_val, dp[i - 1][j - 1] + P)

        dp[i][j] = tmp_val

# N回目の結果算出
last_L, last_P = map(int, input().split())
out = float("inf")
for j in range(last_L + 1, N + 2):
    out = min(out, dp[N - 1][j - 1] + last_P)

if out == float("inf"):
    out = -1
# 出力
print(out)
