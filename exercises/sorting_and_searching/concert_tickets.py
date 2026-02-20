
def binarySearch(hs, t):
    l = 0
    r = len(hs) - 1

    while l < r:
        mid = (l+r) // 2
        if hs[mid] == t:
            return mid
        if t > hs[mid]:
            l = mid + 1
        else:
            r = mid - 1

    if l == r and hs[l] == hs[r]:
        return l

    return -1



if __name__ == '__main__':

    # n, m = map(int, input().split())
    # hs = list(map(int, input().split()))
    # ts = list(map(int, input().split()))

    # hs.sort()

    l = [1, 2, 3, 4, 6, 6, 7, 7, 7]
    print(binarySearch(l, 5))


