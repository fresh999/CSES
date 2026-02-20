if __name__ == '__main__':

    n = int(input())
    x = list(map(int, input().split()))

    l = 0
    m = [-1] * (n+1)
    p = [-1] * n

    for i in range(n):
        lo = 1
        hi = l+1
        while lo < hi:
            mid = (lo + hi) // 2
            if x[m[mid]] >= x[i]:
                hi = mid
            else:
                lo = mid + 1

        new_l = lo
        p[i] = m[new_l - 1]
        m[new_l] = i

        l = max(l, new_l)

    print(l)
