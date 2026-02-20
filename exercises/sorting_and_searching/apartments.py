if __name__ == '__main__':

    n, m, k = map(int, input().split())
    desired = list(map(int, input().split()))
    actual = list(map(int, input().split()))

    desired.sort()
    actual.sort()
    count = 0
    i = j = 0

    while i < n and j < m:
        if actual[j] < desired[i] - k:
            j += 1
        elif actual[j] > desired[i] + k:
            i += 1
        else:
            i += 1
            j += 1
            count += 1

    print(count)




