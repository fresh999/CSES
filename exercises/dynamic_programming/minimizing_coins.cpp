#include <bits/stdc++.h>

#define INF 1000000

using namespace std;




int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

    int n, x;
    cin >> n >> x;
    vector<int> coins(n), best(x+1);

    for (int i=0; i < n; i++)
        cin >> coins[i];

    for (int i=1; i <= x; i++) {
        best[i] = INF+1;
        for (auto c : coins) {
            if (i-c >= 0)
                best[i] = min(best[i], best[i-c] + 1);
        }
    }

    if (best[x] <= INF)
        cout << best[x] << '\n';
    else
        cout << -1 << endl;

    return 0;
}
