from bisect import bisect

if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    towers = [nums[0]]
    for i in range(1, n):
        if nums[i] >= towers[-1]:
            towers.append(nums[i])
        else:
            towers[bisect(towers, nums[i])] = nums[i]

    print(len(towers))
