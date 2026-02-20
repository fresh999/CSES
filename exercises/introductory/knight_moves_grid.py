from math import inf

if __name__ == '__main__':

    n = int(input())
    grid = [[inf for _ in range(n)] for _ in range(n)]
    grid[0][0] = 0


    for i in range(n):
        for j in range(n):
            for s_i in [-1, 1]:
                for s_j in [-1, 1]:
                    k = i + s_i
                    l = j + s_j * 2
                    if 0 <= k < n and 0 <= l < n:
                        grid[k][l] = min(grid[k][l], grid[i][j] + 1)
                        grid[i][j] = min(grid[k][l] + 1, grid[i][j])

                    k = i + s_i * 2
                    l = j + s_j
                    if 0 <= k < n and 0 <= l < n:
                        grid[k][l] = min(grid[k][l], grid[i][j] + 1)
                        grid[i][j] = min(grid[k][l] + 1, grid[i][j])




    for i in range(n):
        print(*grid[i])


