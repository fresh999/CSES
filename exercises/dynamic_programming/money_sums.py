

if __name__ == '__main__':

    n = int(input())
    coins = list(map(int, input().split()))
    max_len = n * max(coins) + 1

    sums = [[0 for _ in range(max_len)] for _ in range(n)]
    sums[0][coins[0]] = 1

    for i in range(1, n):
        seen = {}
        if not sums[i-1][coins[i]]:
            sums[i][coins[i]] = 1
            seen[coins[i]] = True
        for j in range(1, max_len):
            if sums[i-1][j]:
                sums[i][j] = 1
            if j + coins[i] < max_len and sums[i-1][j] and j + coins[i] not in seen:
                sums[i][j + coins[i]] = 1
                seen[j + coins[i]] = True

    count = sum(sums[-1])
    print(count)
    for i in range(max_len):
        if sums[-1][i]:
            print(i, end=' ')
    print('\n')


