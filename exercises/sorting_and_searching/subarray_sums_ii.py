#include <iostream>
#include <map>
#include <vector>

using namespace std;


int main() {

    ios_base::sync_with_stdio(0);
	cin.tie(0);

	int n, x;
	cin >> n >> x;
	vector<int> nums(n);
	for (int i = 0; i < n; i++)
        cin >> nums[i];


	long long prefix_sum = 0;
	long long ans = 0;
	map<long long, int> sums;
	sums[0] = 1;

	for (int k : nums) {
		prefix_sum += k;
		ans += sums[prefix_sum - x];
		sums[prefix_sum]++;
	}

	cout << ans << endl;
}

