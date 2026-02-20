def three_values(nums, n, x):
    for i in range(n):
        l, r = 0, n-1
        target = x - nums[i][0]
        while l < r:
            if l != i and r != i and nums[l][0] + nums[r][0] == target:
                print(nums[i][1] + 1, nums[l][1] + 1, nums[r][1] + 1)
                return
            elif nums[l][0] + nums[r][0] < target:
                l += 1
            else:
                r -= 1

    print('IMPOSSIBLE')

if __name__ == '__main__':

    n, x = tuple(map(int, input().split()))
    nums = list(zip(map(int, input().split()), range(n)))

    # sorting in lexicographic order
    nums.sort()
    three_values(nums, n, x)
