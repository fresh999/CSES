
def minimize(n, coins):
    best = [0]
    for i in range(1, n+1):
        best.append(float('inf'))
        for c in coins:
            if i-c >= 0:
                best[i] = min(best[i], best[i-c] + 1)
    return best[-1]




if __name__ == '__main__':

    n, x = tuple(map(int, input().split()))
    coins = list(map(int, input().split()))
    print(minimize(x, coins))
