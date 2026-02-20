if __name__ == '__main__':

    n = int(input())
    if (n * (n+1) // 2) % 2:
        print('NO')
    else:
        print('YES')
        l = [[f'{n}'], []]
        f = True
        i = n-1
        while i >= 2:
            l[f].append(f'{i}')
            l[f].append(f'{i-1}')
            f = not f
            i -= 2

        if i == 1:
            l[f].append(f'{i}')

        for i in range(2):
            print(len(l[i]))
            print(' '.join(l[i]))





