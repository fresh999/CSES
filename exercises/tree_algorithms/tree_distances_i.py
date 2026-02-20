if __name__ == '__main__':

    n = int(input())
    adj = [[] for _ in range(n)]

    for _ in range(n-1):
        a, b = tuple(map(int, input().split()))
        adj[a-1].append(b-1)

    through_child = [0] * n
    def dfs(c, p):
        best = 0
        for u in adj[c]:
            if u == p:
                continue
            dfs(u, c)
            best = max(best, through_child[u])
        through_child[c] = best + 1

    dfs(0, -1)

    max_length_1 = [0] * n
    max_length_1[0] = through_child[0]
    def dfs2(c, p):
        # want longest path

