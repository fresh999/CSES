if __name__ == '__main__':

    chars = ''.join(sorted(input()))
    n = len(chars)

    cs = {}
    chosen = [False] * n

    def backtrack(s):
        if len(s) == n:
            if s not in cs:
                cs[s] = 1
        else:
            for i in range(n):
                if chosen[i]:
                    continue
                chosen[i] = True
                backtrack(s + chars[i])
                chosen[i] = False

    backtrack('')
    keys = cs.keys()
    print(len(keys))
    print(*keys, sep='\n')

