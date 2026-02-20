if __name__ == '__main__':

    n = int(input())
    weights = list(map(int, input().split()))
    s = best = sum(weights)

    # generate all possible partitions in two subsets
    for b in range(1 << n):
        curr = 0
        for i in range(n):
            if b & (1 << i):
                curr += weights[i]
        diff = abs(2 * curr - s)
        if diff < best:
            best = diff

    print(best)

