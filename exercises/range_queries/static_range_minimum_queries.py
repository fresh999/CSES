if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    xs = list(map(int, input().split()))

    m = 1
    tab = [xs]
    while (1 << m) <= n:
        l = []
        for a in range(n - 2**m + 1):
            w = 2 ** (m-1)
            l.append(min(tab[-1][a], tab[-1][a+w]))
        tab.append(l)
        m += 1

    ans = []
    for _ in range(q):
        a, b = tuple(map(int, input().split()))
        k = 0
        while (1 << k+1) < b-a+1:
            k += 1
        ans.append(min(tab[k][a-1], tab[k][b - 2**k]))

    print(*ans, sep='\n')
