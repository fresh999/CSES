if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    forest = [input() for _ in range(n)]

    # ps[i][j] contains the number of trees in the rectangle with opposite vertices (1, 1), (i, j)
    ps = [[0] * (n+1) for _ in range(n+1)]
    for i in range(n):
        for j in range(n):
            ps[i+1][j+1] = ps[i][j+1] + ps[i+1][j] - ps[i][j]
            if forest[i][j] == '*':
                ps[i+1][j+1] += 1

    ans = []
    for _ in range(q):
        i, j, k, l = tuple(map(int, input().split()))
        ans.append(ps[k][l] - ps[k][j-1] - ps[i-1][l] + ps[i-1][j-1])

    print(*ans, sep='\n')
