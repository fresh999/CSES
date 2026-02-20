if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    xs = list(map(int, input().split()))

    p_sums = [0]
    for x in xs:
        p_sums.append(p_sums[-1] + x)

    ans = []
    for _ in range(q):
        a, b = tuple(map(int, input().split()))
        ans.append(p_sums[b] - p_sums[a-1])

    print(*ans, sep='\n')
