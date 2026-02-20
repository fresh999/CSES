if __name__ == '__main__':

    n = int(input())
    nums = list(map(int, input().split()))

    ans = [0] * n
    stack = [0]

    for i in range(1, n):
        if nums[i] > nums[stack[-1]]:
            ans[i] = stack[-1] + 1
        else:
            while stack and nums[i] <= nums[stack[-1]]:
                stack.pop()
            if stack:
                ans[i] = stack[-1] + 1

        stack.append(i)

    print(*ans)

