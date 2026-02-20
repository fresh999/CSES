





if __name__ == '__main__':

    n = int(input())
    grid = [input() for _ in range(n)]
    mod = 10**9 + 7
    count = []

    for i in range(n):
        count.append([])
        for j in range(n):
            c = 1 if grid[i][j] == '.' else 0
            s = 1 if i == 0 and j == 0 else 0
            if i > 0:
                s += count[i-1][j]
                s %= mod
            if j > 0:
                s += count[i][j-1]
                s %= mod
            count[i].append(c * s)

    print(count[-1][-1])

