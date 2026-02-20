def min_moves(l):


    return ans


if __name__ == '__main__':

    n = int(input())
    l = input().split(' ')

    curr_max = int(l[0])
    ans, i = 0, 1
    while i < len(l):
        if int(l[i]) < curr_max:
            ans += (curr_max - int(l[i]))
        else:
            curr_max = int(l[i])

        i += 1

    print(ans)


