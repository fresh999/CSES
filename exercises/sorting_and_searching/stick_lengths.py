if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    nums.sort()

    mid = n // 2
    print((2 * (mid + 1) - n) * nums[mid] - sum(nums[:mid + 1]) + sum(nums[mid + 1:]))
