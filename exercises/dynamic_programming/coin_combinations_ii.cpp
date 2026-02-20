#include <bits/stdc++.h>

using namespace std;















int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

    int mod = 1e9 + 7;

    int n, x;
    cin >> n >> x;
    vector<int> coins(n), count(x+1, 0);
    count[0] = 1;

    for (int i=0; i < n; i++)
        cin >> coins[i];

    sort(coins.begin(), coins.end(), greater<int>());

    for (auto c : coins) {
        for (int i=1; i <= x; i++) {
            if (i-c >= 0) {
                count[i] += count[i-c];
                count[i] %= mod;
            }
        }
    }

    cout << count[x] << endl;



    return 0;
}
