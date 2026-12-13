// Exhaustively score sorted, positive integer eight-weight vectors up to a cap.
#include <algorithm>
#include <array>
#include <bit>
#include <bitset>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <string_view>
#include <utility>

namespace {

#ifndef SEARLES_DIMENSION
#define SEARLES_DIMENSION 8
#endif
constexpr int dimension = SEARLES_DIMENSION;
static_assert(dimension >= 2 && dimension <= 8);
constexpr int subset_count = 1 << dimension;
constexpr int fibonacci_bound = [] {
    int a = 0, b = 1;
    for (int i = 0; i <= dimension; ++i) {
        const int next = a + b;
        a = b;
        b = next;
    }
    return a;
}();
constexpr int maximum_cap = 134;
constexpr int maximum_total = 355;
using Weights = std::array<int, dimension>;
using Sums = std::bitset<dimension * maximum_cap + 1>;

int flippable_count(const Weights& weights) {
    // Sorting pairs also provides the mask of each adjacent subset.
    std::array<std::pair<int, int>, subset_count> order{};
    for (unsigned mask = 1; mask < subset_count; ++mask) {
        order[mask] = {
            order[mask & (mask - 1)].first + weights[std::countr_zero(mask)],
            static_cast<int>(mask)
        };
    }
    std::sort(order.begin(), order.end());

    // Each translated adjacency has the same pair after cancellation.
    std::array<int, subset_count - 1> classes{};
    for (int i = 1; i < subset_count; ++i) {
        const int a = order[i - 1].second;
        const int b = order[i].second;
        classes[i - 1] = ((a & ~b) << dimension) | (b & ~a);
    }
    std::sort(classes.begin(), classes.end());

    int count = 0;
    for (auto first = classes.begin(); first != classes.end();) {
        const auto last = std::upper_bound(first, classes.end(), *first);
        const unsigned support = (*first >> dimension) | (*first & (subset_count - 1));
        const int translates = 1 << (dimension - std::popcount(support));
        count += last - first == translates;
        first = last;
    }
    return count;
}

enum class Bound { largest, total };

class Search {
public:
    Search(Bound bound, int limit) : bound(bound), limit(limit) {}

    void run(int first, int last) {
        for (int weight = first; weight <= last; ++weight) {
            weights[0] = weight;
            Sums sums;
            sums.set(0).set(weight);
            visit(sums, weight, 1);
        }
        std::cout << (bound == Bound::total ? "total cap " : "cap ") << limit << " first " << first << '-' << last
                  << " vectors " << checked << " maximum " << max_score
                  << " counterexamples " << counterexamples << '\n';
    }

private:
    void visit(const Sums& sums, int total, int used) {
        const int remaining = dimension - used;
        const int spacing = remaining * (remaining - 1) / 2;
        const int largest_possible_total =
            bound == Bound::total ? limit : total + remaining * limit - spacing;
        // Distinct integer subset sums require room for subset_count integers.
        if (largest_possible_total < subset_count - 1)
            return;

        int lower = weights[used - 1] + 1;
        if (remaining == 1)
            lower = std::max(lower, subset_count - 1 - total);
        const int upper = bound == Bound::total
            ? (limit - total - spacing) / remaining
            : limit - remaining + 1;
        for (int weight = lower; weight <= upper; ++weight) {
            const Sums translated = sums << weight;
            if ((sums & translated).any())
                continue;
            weights[used] = weight;
            if (remaining > 1) {
                visit(sums | translated, total + weight, used + 1);
                continue;
            }
            ++checked;
            const int score = flippable_count(weights);
            if (score > max_score || score > fibonacci_bound) {
                std::cout << "score " << score;
                for (int entry : weights)
                    std::cout << ' ' << entry;
                std::cout << std::endl;
            }
            max_score = std::max(max_score, score);
            counterexamples += score > fibonacci_bound;
        }
    }

    const Bound bound;
    const int limit;
    Weights weights{};
    std::uint64_t checked = 0;
    int max_score = 0;
    std::uint64_t counterexamples = 0;
};

} // namespace

int main(int argc, char** argv) {
    const bool total = argc > 1 && std::string_view(argv[1]) == "--total";
    const int offset = total ? 1 : 0;
    if (argc != 2 + offset && argc != 4 + offset) {
        std::cerr << "Usage: bounded-flips [--total] LIMIT [FIRST LAST]\n";
        return 1;
    }
    const int limit = std::atoi(argv[1 + offset]);
    const int upper = total ? (limit - dimension * (dimension - 1) / 2) / dimension
                            : limit - dimension + 1;
    const int first = argc == 4 + offset ? std::atoi(argv[2 + offset]) : 1;
    const int last = argc == 4 + offset ? std::atoi(argv[3 + offset]) : upper;
    if (limit > (total ? maximum_total : maximum_cap) ||
        first < 1 || first > last || last > upper) {
        std::cerr << "Require 1 <= FIRST <= LAST within the chosen limit. "
                     "Largest-weight cap is at most 134 and total cap at most 355.\n";
        return 1;
    }
    Search(total ? Bound::total : Bound::largest, limit).run(first, last);
}

