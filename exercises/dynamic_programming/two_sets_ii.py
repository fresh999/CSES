if __name__ == '__main__':

    n = int(input())
    mod = 10 ** 9 + 7

    s = n * (n+1) // 2

    if s%2:
        print(0)
    else:
        t = s // 2
        dp = [0] * (t+1)
        dp[0] = 1

        for i in range(1, n):
            for j in range(t, i-1, -1):
                dp[j] += dp[j-i]
                dp[j] %= mod

        print(dp[t])



