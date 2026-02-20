if __name__ == '__main__':

    n = int(input())

    l = [0, 6, 28, 96]
    curr = 96
    for i in range(min(4, n)):
        print(l[i])
    if n > 4:
        for i in range(4, n):
            curr += i * (2 * i**2 + 3*i - 7) + 8
            print(curr)


