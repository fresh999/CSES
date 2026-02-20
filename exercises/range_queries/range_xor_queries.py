if __name__ == '__main__':

    n, q = tuple(map(int, input().split()))
    xs = list(map(int, input().split()))

    prefix_sums = [0]
    for i in range(n):
        prefix_sums.append(prefix_sums[-1] ^ xs[i])

    ans = []
    for _ in range(q):
        a, b = tuple(map(int, input().split()))
        ans.append(prefix_sums[a-1] ^ prefix_sums[b])

    print(*ans, sep='\n')
