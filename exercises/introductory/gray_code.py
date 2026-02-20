def gray(n):
    if n == 1:
        return ['0', '1']

    t = gray(n-1)
    return [''.join(['0', t[i]]) for i in range(len(t))] + [''.join(['1', t[i]]) for i in range(len(t) - 1, -1, -1)]


if __name__ == '__main__':

    n = int(input())

    for s in gray(n):
        print(s)



