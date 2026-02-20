#include <bits/stdc++.h>

using namespace std;




bool comp1(const array<int, 2>& a, const array<int, 2>& b) {
    return a[0] < b[0];
}

bool comp2(const array<int, 2>& a, const array<int, 2>& b) {
    return a[1] < b[1];
}

bool comp10(const array<int, 2>& a, const array<int, 2>& b) {
    return a[1] < b[0];
}

bool comp01(const array<int, 2>& a, const array<int, 2>& b) {
    return a[0] < b[1];
}



int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    vector<array<int, 2>> arr(n);
    for (int i = 0; i < n; i++)
        cin >> arr[i][0] >> arr[i][1];
    vector<array<int, 2>> dep = arr;

    sort(arr.begin(), arr.end(), comp1);
    sort(dep.begin(), dep.end(), comp2);

    auto it = upper_bound(arr.begin(), arr.end(), dep[0], comp10);
    auto left = dep.begin();
    int max_count = 0;

    do {
        int curr_count = it - arr.begin() - (left - dep.begin());
        if (curr_count > max_count)
            max_count = curr_count;
        left = upper_bound(dep.begin(), dep.end(), *it, comp01);
        it = upper_bound(it, arr.end(), *left, comp10);
    }
    while(it != arr.end());


    int curr_count = it - arr.begin() - (left - dep.begin());
    if (curr_count > max_count)
        max_count = curr_count;

    cout << max_count << endl;



    return 0;
}
