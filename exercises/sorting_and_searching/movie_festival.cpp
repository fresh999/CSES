#include <bits/stdc++.h>

using namespace std;

bool comp(const array<long, 2> &arr1, const array<long, 2> &arr2) {
    if (arr1[1] == arr2[1])
        return arr1[0] < arr2[0];
    return arr1[1] < arr2[1];
}


int main() {

    int n;
    vector<array<long, 2>> times;

    cin >> n;
    for (int i = 0; i < n; i++) {
        long a, b;
        cin >> a >> b;
        times.push_back({a, b});
    }

    sort(times.begin(), times.end(), comp);

    int count, curr, i;
    count = i = 1;
    curr = 0;

    while (i < n) {
        if (times[curr][1] <= times[i][0]) {
            ++count;
            curr = i;
        }
        ++i;
    }

    cout << count << "\n";

}
