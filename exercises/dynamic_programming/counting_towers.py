def mul(a, b):
    dim = len(a)
    res = [[0] * dim for _ in range(dim)]
    for i in range(dim):
        for j in range(dim):
            for k in range(dim):
                res[i][j] += a[i][k] * b[k][j]
    return res

def mod(a, r):
    dim = len(a)
    for i in range(dim):
        for j in range(dim):
            a[i][j] %= r
    return a

def pow(m, n, r):
    if n == 0:
        return [[1, 0], [0, 1]]

    t = mod(mul(m, m), r)
    if n % 2 == 0:
        return mod(pow(t, n // 2, r), r)
    return mod(mul(m, pow(t, (n-1) // 2, r)), r)

if __name__ == '__main__':

    t = int(input())
    heights = [int(input()) for _ in range(t)]
    r = 10 ** 9 + 7

    m = [[2, 1], [1, 4]]
    for h in heights:
        m_new = pow(m, h-1, r)
        print((m_new[0][0] + m_new[0][1] + m_new[1][0] + m_new[1][1]) % r)







