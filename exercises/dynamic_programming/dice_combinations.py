

def diceCombinations(n):
    mod = 10**9 + 7
    count = [1]
    for i in range(1, n+1):
        count.append(0)
        for j in range(1, 7):
            if i-j >= 0:
                count[i] += count[i-j]
                count[i] %= mod
    return count[-1]




if __name__ == '__main__':

    n = int(input())
    print(diceCombinations(n))
