

if __name__ == '__main__':

    s = input()
    table = {}
    odd_count = 0
    for c in s:
        if c in table:
            odd_count += (-1) ** (table[c] % 2)
            table[c] += 1
        else:
            table[c] = 1
            odd_count += 1

    if odd_count > 1:
        print('NO SOLUTION')
    else:
        c = None
        ss = ''
        for k in table:
            if not (table[k] % 2):
                ss += k * (table[k] // 2)
            else:
                c = k

        sss = ss[::-1]
        if c:
            ss += c * table[c]
        print(ss + sss)
