if __name__ == '__main__':

    n = int(input())
    a = list(map(int, input().split()))

    dp = [0] * n
    dp[0] = 1
    s = count = 0
    for b in a:
        s += b
        s %= n
        if dp[s] > 0:
            count += dp[s]
            dp[s] += 1
        else:
            dp[s] = 1

    print(count)

