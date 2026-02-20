if __name__ == '__main__':

    n = int(input())
    nums = list(map(lambda s: int(s) - 1, input().split()))

    ans = 1
    seen = [False for _ in range(n)]
    for i in range(n):
        if nums[i] < n-1 and seen[nums[i] + 1]:
            ans += 1
        seen[nums[i]] = True

    print(ans)
