if __name__ == '__main__':

    n, x = tuple(map(int, input().split()))
    nums = list(map(int, input().split()))

    l = s = count = 0

    for i in range(n):
        s += nums[i]
        if s == x:
            count += 1
            s -= nums[l]
            l += 1
        elif s > x:
            while s > x:
                s -= nums[l]
                l += 1
                if s == x:
                    count += 1

    print(count)

