def solve(nums):
    a, b = nums[0], nums[1]
    if (a+b) % 3:
        print('NO')
    else:
        c = (a+b) // 3
        d = a-b
        m = c+d
        n = c-d
        if m%2 or n%2 or m < 0 or n < 0:
            print('NO')
        else:
            print('YES')


if __name__ == '__main__':

    t = int(input())
    l = []

    for _ in range(t):
        l.append(list(map(int, input().split())))
    for s in l:
        solve(s)
