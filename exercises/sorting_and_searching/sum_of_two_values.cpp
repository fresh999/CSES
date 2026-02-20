#include <bits/stdc++.h>

using namespace std;





bool comp(int a, const array<int, 2>& b) {
    return a < b[0];
}








int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, x;
    cin >> n >> x;

    vector<array<int, 2>> nums(n);
    for (int i = 0; i < n; i++) {
        cin >> nums[i][0];
        nums[i][1] = i;
    }

    sort(nums.begin(), nums.end());

    auto l = nums.begin();
    auto r = upper_bound(l, nums.end(), x - l->at(0), comp);

    while (r-l > 1) {
        if (l->at(0) + (r-1)->at(0) == x) {
            cout << l->at(1) + 1 << " " << (r-1)->at(1) + 1 << endl;
            break;
        }

        ++l;
        r = upper_bound(l, nums.end(), x - l->at(0), comp);
    }

    if (r-l <= 1)
        cout << "IMPOSSIBLE" << endl;


    return 0;
}
