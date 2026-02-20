#include <stdio.h>


int is_possible(int *, int);

int main(void) {

    int c, len = 0;
    int chars[26] = {0};
    int filled = 0;
    int last_char = -1;

    while ((c = getchar()) != '\n' && c != EOF) {
        len++;
        chars[c-'A']++;
    }

    char buf[len+1];
    int p = 0;

    for (int i = 0; i < len; i++) {
        for (c = 0; c < 26; c++) {
            if (chars[c] == 0 || c == last_char)
                continue;

            chars[c]--;
            if (is_possible(chars, c)) {
                last_char = c;
                filled++;
                buf[p++] = 'A'+c;
                break;
            }
            else
                chars[c]++;
        }
    }

    buf[p] = '\0';
    if (filled < len)
        printf("%d\n", -1);
    else
        printf("%s\n", buf);

    return 0;
}


int is_possible(int *chars, int c) {
    int mode = c;
    int left_to_fill = 0;
    for (int i = 0; i < 26; i++) {
        left_to_fill += chars[i];
        if (chars[i] > chars[mode])
            mode = i;
    }
    return (chars[mode] <= (left_to_fill + 1) / 2 && chars[c] <= left_to_fill / 2);
}

