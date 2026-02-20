#include <bits/stdc++.h>

using namespace std;


class Range {
    public:
        long l, r;
        int ind;

        bool operator <(const Range & range) {
            if (l == range.l)
                return r > range.r;
            return l < range.l;
        }
};




int main() {

    ios::sync_with_stdio(0);
	cin.tie(0);

    int n;
    cin >> n;
    vector<Range> ranges(n);
    vector<int> contains(n, 0), is_contained(n, 0);

    for (int i=0; i < n; i++) {
        cin >> ranges[i].l >> ranges[i].r;
        ranges[i].ind = i;
    }
    sort(ranges.begin(), ranges.end());

    long running_min = ranges[n-1].r;
    long running_max = ranges[0].r;
    for (int i=1; i < n; i++) {
        if (ranges[n-1-i].r >= running_min)
            contains[ranges[n-1-i].ind] = 1;
        running_min = min(running_min, ranges[n-1-i].r);

        if (ranges[i].r <= running_max)
            is_contained[ranges[i].ind] = 1;
        running_max = max(running_max, ranges[i].r);
    }

    for (int i=0; i < n; i++)
        cout << contains[i] << ' ';
    cout << '\n';
    for (int i=0; i < n; i++)
        cout << is_contained[i] << ' ';
    cout << '\n';






    return 0;
}
