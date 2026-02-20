if __name__ == '__main__':

    n = int(input())
    ts = list(map(int, input().split()))

    m = max(ts)
    s = sum(ts)
    if m > s-m:
        print(2*m)
    else:
        print(s)
