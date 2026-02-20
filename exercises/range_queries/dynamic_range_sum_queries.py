if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    xs = list(map(int, input().split()))

    # binary indexed tree. The array is 1-indexed, hence the n+1 length
    # tree[k] = sum(k - p(k) + 1, k), p(k) highest power of two that divides k
    tree = [0] * (n+1)

    def sum(t, k):
        s = 0
        while k >= 1:
            s += t[k]
            k -= k & (-k)
        return s

    def update(t, k, u):
        d = u - xs[k-1]
        xs[k-1] = u
        while k <= n:
            t[k] += d
            k += (k & (-k))

    s = tree[1] = xs[0]
    for i in range(1, n):
        s += xs[i]
        p = (i+1) & (-i-1)
        tree[i+1] = s - sum(tree, i+1-p)

    ans = []
    for _ in range(q):
        f, a, b = tuple(map(int, input().split()))
        if f == 1:
            update(tree, a, b)
        else:
            ans.append(sum(tree, b) - sum(tree, a-1))

    print(*ans, sep='\n')
