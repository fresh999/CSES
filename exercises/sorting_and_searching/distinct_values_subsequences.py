if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    count = 1
    mod = 10 ** 9 + 7
    freq = {}

    for k in nums:
        if k in freq:
            freq[k] += 1
        else:
            freq[k] = 1

    for k in freq:
        count *= (freq[k]+1)
        count = count % mod

    print((count - 1) % mod)

