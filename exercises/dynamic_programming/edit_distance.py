if __name__ == '__main__':

    s, t = input(), input()
    n, m = len(s), len(t)

    # dp[i][j] = edit distance between s[:i] and t[:j]
    dp = [[0] * (m+1) for _ in range(n+1)]
    dp[0] = list(range(m+1))
    for i in range(1, n+1):
        dp[i][0] = i

    for i in range(1, n+1):
        for j in range(1, m+1):
            if s[i-1] == t[j-1]:
                dp[i][j] = min(dp[i-1][j-1], dp[i][j-1] + 1, dp[i-1][j] + 1)
            else:
                dp[i][j] = min(dp[i-1][j-1] + 1, dp[i][j-1] + 1, dp[i-1][j] + 1)

    print(dp[-1][-1])
