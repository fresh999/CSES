if __name__ == '__main__':
    n = int(input())
    s = n * (n+1) // 2
    nums = input().split(' ')

    for i in range(n-1):
        s -= int(nums[i])

    print(s)
