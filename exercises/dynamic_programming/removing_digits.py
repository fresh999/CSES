
def get_max_digit(n):
    res = -1
    while n > 0:
        res = max(res, n % 10)
        n = n // 10
    return res


if __name__ == '__main__':

    n = int(input())
    count = 0


    while n > 0:
        n -= get_max_digit(n)
        count += 1

    print(count)

