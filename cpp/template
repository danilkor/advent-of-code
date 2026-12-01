#include <bits/stdc++.h>
#include <aoc.hpp>
#include <string_stuff.hpp>

using namespace std;

long long p1(const vector<string> &lines) {
    long long result {0};


    return result;
}

long long p2(const vector<string> &lines) {
    long long result {0};



    return result;
}



int main() {
    // Timing
    using clock = std::chrono::steady_clock;

    // Performance
    ios_base::sync_with_stdio(false);

    // Input + solutions
    const auto input = aoc::slurp_lines("/dev/stdin");

    auto start = clock::now();
    long long s1 = p1(input);
    auto p1End = clock::now();

    cout << fixed << setprecision(6);
    cout << "P1: " << s1 << endl;
    std::chrono::duration<double> p1Elapsed = p1End - start;
    cout << "in: " << p1Elapsed.count() << " sec\n";

    start = clock::now();
    long long s2 = p2(input);
    auto end = clock::now();

    cout << "P2: " << s2 << endl;
    std::chrono::duration<double> elapsed = end - start;
    cout << "in: " << elapsed.count() << " sec\n";

    // Timer results
    cout << "\n\nTime taken: \n"
         << fixed << setprecision(6)
	 << "P1: "
         << p1Elapsed.count() << " sec\n"
	 << "P2: "
         << elapsed.count() << " sec\n";
    return 0;
}
