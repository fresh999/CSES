def collatz(n):
    if n > 1:
        print(n, end=' ')
        if n%2 == 0:
            collatz(n//2)
        else:
            collatz(3*n + 1)

    else:
        print(n)

if __name__ == '__main__':

    n = int(input())
    collatz(n)

