#include <bits/stdc++.h>

using namespace std;




int main() {

    ios::sync_with_stdio(0);
    cin.tie(0);

	int n;
    cin >> n;

    vector<array<int, 3>> clients(n);
    for (int i = 0; i < n; i++) {
        int a, b;
        cin >> clients[i][0] >> clients[i][1];
        clients[i][2] = i;
    }

    sort(clients.begin(), clients.end());
    priority_queue<pair<int, int>> q;
    priority_queue<int> rooms;
    int n_rooms = 0;
    vector<int> ans(n);


    for (auto v : clients) {
        int arr = v[0];
        while (!q.empty() && -q.top().first < arr) {
            int room_number = q.top().second;
            rooms.push(room_number);
            q.pop();
        }
        if (rooms.empty()) {
            ++n_rooms;
            q.push(make_pair(-v[1], n_rooms));
            ans[v[2]] = n_rooms;
        }
        else {
            int room_number = rooms.top();
            rooms.pop();
            q.push(make_pair(-v[1], room_number));
            ans[v[2]] = room_number;
        }
    }

    cout << n_rooms << endl;
    for  (auto r : ans)
        cout << r << " ";
    cout << endl;


    return 0;
}
