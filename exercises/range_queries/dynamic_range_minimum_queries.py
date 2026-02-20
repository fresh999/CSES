if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    stree = [0] * n + list(map(int, input().split()))

    def st_min(tree, a, b):
        a += n
        b += n
        ans = tree[b]
        while a <= b:
            if a%2 == 1:
                ans = min(ans, tree[a])
                a += 1
            if b%2 == 0:
                ans = min(ans, tree[b])
                b -= 1
            a = a // 2
            b = b // 2
        return ans

    def update(tree, k, u):
        k += n
        tree[k] = u
        while k // 2 >= 1:
            k = k // 2
            tree[k] = min(tree[2*k], tree[2*k + 1])

    # build stree
    for i in range(n):
        i = (i+n) // 2
        while i >= 1:
            stree[i] = min(stree[2*i], stree[2*i + 1])
            i = i // 2

    ans = []
    for _ in range(q):
        f, a, b = tuple(map(int, input().split()))
        if f == 1:
            update(stree, a-1, b)
        else:
            ans.append(st_min(stree, a-1, b-1))

    print(*ans, sep='\n')
