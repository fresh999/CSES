if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    nums.sort()
    count = 1
    i = 1
    while i < len(nums):
        if nums[i] != nums[i-1]:
            count += 1
        i += 1

    print(count)

