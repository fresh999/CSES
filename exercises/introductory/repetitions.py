def longestRepetition(s):
    longest = 1
    curr = 1
    i = 1
    while i < len(s):
        if s[i] == s[i-1]:
            curr += 1
        else:
            longest = max(longest, curr)
            curr = 1

        i += 1

    return max(longest, curr)



if __name__ == '__main__':

    print(longestRepetition(input()))
