if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    best = curr = start = 0
    table = {}

    for i in range(n):
        if nums[i] not in table:
            table[nums[i]] = i
            curr += 1
        elif table[nums[i]] >= start:
            start = table[nums[i]] + 1
            curr = i - start + 1
            table[nums[i]] = i
        else:
            curr += 1
            table[nums[i]] = i
        best = max(curr, best)

    print(best)
