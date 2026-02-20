#include <bits/stdc++.h>

using namespace std;
















int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

    int n;
    cin >> n;

    long best, sum;
    cin >> best;
    sum = best;
    for (int i = 1; i < n; i++) {
        long a;
        cin >> a;
        sum = max(a, a + sum);
        best = max(sum, best);
    }

    cout << best << endl;





    return 0;
}
