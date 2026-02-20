
if __name__ == '__main__':

    n, m = list(map(int, input().split()))
    nums = list(map(int, input().split()))
    mod = 10 ** 9 + 7

    partial = [[0 for _ in range(m)] for _ in range(n)]
    if nums[0] != 0:
        partial[0][nums[0] - 1] = 1
    else:
        partial[0] = [1 for _ in range(m)]

    for i in range(1, n):
        if nums[i] != 0:
            partial[i][nums[i] - 1] = partial[i-1][nums[i] - 1]
            if nums[i] > 1:
                partial[i][nums[i] - 1] += partial[i-1][nums[i] - 2]
                partial[i][nums[i] - 1] %= mod
            if nums[i] < m:
                partial[i][nums[i] - 1] += partial[i-1][nums[i]]
                partial[i][nums[i] - 1] %= mod
        else:
            for j in range(m):
                partial[i][j] = partial[i-1][j]
                if j > 0:
                    partial[i][j] += partial[i-1][j-1]
                    partial[i][j] %= mod
                if j < m-1:
                    partial[i][j] += partial[i-1][j+1]
                    partial[i][j] %= mod

    ans = 0
    for p in partial[-1]:
        ans += p
        ans %= mod

    print(ans)

