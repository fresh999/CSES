if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    nums.sort()
    if nums[0] > 1:
        print(1)
    else:
        ans = nums[0] + 1
        for i in range(1, n):
            if nums[i] > ans:
                break
            ans += nums[i]

        print(ans)

