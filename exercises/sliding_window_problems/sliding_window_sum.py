if __name__ == '__main__':

    n, k = list(map(int, input().split()))
    x, a, b, c = list(map(int, input().split()))

    prefix_sums = [0, x]
    for i in range(2, n+1):
        x_i = (a * (prefix_sums[i-1] - prefix_sums[i-2]) + b) % c
        prefix_sums.append(prefix_sums[i-1] + x_i)

    ans = prefix_sums[k]
    for i in range(k+1, n+1):
        ans ^= (prefix_sums[i] - prefix_sums[i-k])

    print(ans)

