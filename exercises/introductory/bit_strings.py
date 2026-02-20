if __name__ == '__main__':

    n = int(input())

    curr = 2
    spares = []
    while n > 1:
        if n%2:
            spares.append(curr)
            curr = (curr ** 2) % (10**9 + 7)
        else:
            curr = (curr ** 2) % (10**9 + 7)
        n = n // 2

    for i in spares:
        curr = (curr * i) % (10**9 + 7)

    print(curr)
