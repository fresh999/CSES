if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    freq = {}
    repeats = 0

    l = r = 0
    ans = 0

    while r < n:
        if nums[r] not in freq:
            freq[nums[r]] = 1
        else:
            freq[nums[r]] += 1

        if freq[nums[r]] == 2:
            repeats += 1

        while repeats > 0:
            freq[nums[l]] -= 1

            if freq[nums[l]] == 1:
                repeats -= 1

            l += 1

        ans += r-l+1
        r += 1

    print(ans)
