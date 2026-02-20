if __name__ == '__main__':

    n, x = map(int, input().split())
    weights = list(map(int, input().split()))

    weights.sort()
    count = l = 0
    r = n-1

    while l <= r:
        if weights[r] <= x:
            count += 1
            if weights[l] <= x - weights[r]:
                l += 1
        r -= 1



    print(count)
