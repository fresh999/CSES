from bisect import bisect_left


if __name__ == '__main__':

    n, k = list(map(int, input().split()))
    x, a, b, c = list(map(int, input().split()))

    xs = [x]
    for i in range(1, n):
        xs.append((a * xs[-1] + b) % c)

    w = [x]
    for i in range(1, k):
        # while w and xs[i] <= w[-1]:
        #     w.pop()
        j = bisect_left(w, xs[i])
        w = w[:j]
        w.append(xs[i])

    ans = w[0]
    for i in range(k, n):
        # while w and xs[i] <= w[-1]:
        #     w.pop()
        j = bisect_left(w, xs[i])
        w = w[:j]
        w.append(xs[i])
        if w[0] == xs[i-k]:
            w = w[1:]
        ans ^= w[0]

    print(ans)



