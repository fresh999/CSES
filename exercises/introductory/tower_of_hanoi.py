# s, e, h are some permutation of 1, 2, 3
# s -> start
# e -> end
# h -> help
def hanoi(n, s, e, h):
    if n == 1:
        return [(s, e)]

    first = hanoi(n-1, s, h, e)
    first.append((s, e))
    second = hanoi(n-1, h, e, s)

    return first + second







if __name__ == '__main__':

    n = int(input())

    moves = hanoi(n, 1, 3, 2)
    print(len(moves))
    for a, b in moves:
        print(f'{a} {b}')
