if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    xs = list(map(int, input().split()))

    diffs = [xs[0]] + [xs[i] - xs[i-1] for i in range(1, n)]

    # binary indexed tree to process sum queries
    bit = [0] * (n+1)

    def sum(k):
        s = 0
        while k >= 1:
            s += bit[k]
            k -= k & (-k)
        return s

    def add(k, x):
        while k <= n:
            bit[k] += x
            k += k & (-k)

    # build bit
    s = bit[1] = diffs[0]
    for i in range(1, n):
        s += diffs[i]
        p = (i+1) & (-i-1)
        bit[i+1] = s - sum(i+1-p)

    ans = []
    for _ in range(q):
        op = tuple(map(int, input().split()))
        if len(op) == 2:
            ans.append(sum(op[1]))
        else:
            _, a, b, x = op
            add(a, x)
            if b < n:
                add(b+1, -x)

    print(*ans, sep='\n')
