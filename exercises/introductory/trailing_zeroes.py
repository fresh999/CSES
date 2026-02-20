if __name__ == '__main__':

    n = int(input())

    res = 0
    while n >= 1:
        n = n // 5
        res += n

    print(res)
