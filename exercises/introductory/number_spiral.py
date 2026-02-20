from math import sqrt

def find_value(y, x):
    if y >= x:
        f = y%2
        return (y - f) ** 2 - ((-1) ** f) * (x - (not f))

    f = x%2
    return (x - (not f)) ** 2 - ((-1) ** (not f) * (y-f))




if __name__ == '__main__':

    t = int(input())
    l = []
    for _ in range(t):
        y, x = list(map(int, input().split(' ')))
        l.append(find_value(y, x))

    for n in l:
        print(n)


# fix (2, 3) case
