# Balanced binary arrays

For each row count $n$, column count $d$, and row limit $r$, count the labelled binary arrays with row sums at most $r$ and all column sums equal to $k$. The conjecture asks whether the generating polynomial in $k$ has only real roots. The published statement reports checks through $n=40$ for $r=2$ and $4\le d\le12$. [Statement and prior bounds](https://www.symmetricfunctions.com/realRootedOpenProblems.htm#openProblemsGraphs)

## Exact search

The C++ engine stores the histogram of column loads as a packed sorted tuple. Choosing $b_j$ out of the $m_j$ columns of load $j$ gives a transition of multiplicity $\prod_j\binom{m_j}{b_j}$, subject to $\sum_j b_j\le r$. All labelled partial arrays with the same tuple have the same transition multiplicities. The diagonal state $(k,\ldots,k)$ gives that coefficient. Counts are arbitrary-precision integers. Every row also checks that the sum over states equals the total number of unrestricted legal row sequences.

The Python driver counts real roots exactly with Sturm's theorem, including multiplicities. It compares published coefficients and replays the first five rows of each run with a separate recurrence. That recurrence starts at a specified diagonal and subtracts individually enumerated row masks from the remaining column sums. If a row fails, the driver computes every coefficient again with the separate recurrence, verifies the real-root deficit, writes the JSON witness, and stops. A saved witness can be replayed without the C++ engine.

## Reproduce

From this directory, run `python3 -B verify_small_arrays.py` for a dependency-free cross-check. It enumerates labelled arrays with one to four rows and columns at every row cap, then compares their counts by common column sum with the exact Python counter.

Run from this directory with Python, a C++20 compiler and the Boost headers. On macOS with Homebrew Boost, build and run as follows.

```sh
c++ -O3 -std=c++20 -I "$(brew --prefix boost)/include" count_arrays.cpp -o /tmp/count-balanced-arrays
python3 -B search_arrays.py 2 4 90 --engine /tmp/count-balanced-arrays
python3 -B search_arrays.py 3 5 45 --engine /tmp/count-balanced-arrays
python3 -B search_arrays.py 3 6 32 --engine /tmp/count-balanced-arrays
python3 -B search_arrays.py 4 5 36 --engine /tmp/count-balanced-arrays
```

The positional parameters are the row limit, number of columns, and maximum number of rows, respectively. The engine processes each row count from one through the requested maximum and uses memory proportional to the active states. Increase the maximum gradually for wider arrays. Change the witness destination with `--witness`; verify an existing witness with `python3 -B search_arrays.py --replay counterexample.json`.

## First sweep

| Row limit | Columns | Row counts tested | Maximum polynomial degree |
| --- | --- | --- | --- |
| 2 | 4 | 1–90 | 45 |
| 3 | 5 | 1–45 | 27 |
| 3 | 6 | 1–32 | 16 |
| 4 | 5 | 1–36 | 28 |

All 203 polynomials passed exact counts. In particular, the four-column rank-two computation extends the published grid for this pair from 40 to 90 rows. This is bounded verification. The general conjecture is still open in the sources checked.

## Background search

The [background worker](background_search.py) runs one counting engine at a time across 21 parameter families. It gives every eligible family a block before starting the next round. Within a round it checks families with weaker observed Newton ratios earlier. That score only orders the work. Every new polynomial receives a complete Sturm count.

Each verified row updates an atomic JSON checkpoint. The four first-sweep ranges enter the checkpoint as the prior baseline. After interruption, the program regenerates the dynamic-programming states needed by the engine and skips repeated root counts. A file lock prevents two workers from writing in the same directory.

The default cap is 1,800,000 frontier states, with at most one old and one developing frontier in memory. A family that reaches the cap yields to the others. If every family reaches its limit, the worker exits with the final checkpoint. A candidate with an independently verified nonreal root instead stops the run and writes a replayable witness.

Compile the engine as above, then choose a persistent directory for the checkpoint and log. For example:

```sh
state_dir="$HOME/Library/Application Support/math-proofs/balanced-binary-arrays"
mkdir -p "$state_dir"
nohup nice -n 12 python3 -B background_search.py --directory "$state_dir" \
  --engine /tmp/count-balanced-arrays > "$state_dir/worker.log" 2>&1 </dev/null &
```

Running the command again after an interruption resumes from the saved row counts. Keep the compiled engine at a persistent path if you plan to resume after a reboot.

### Continuing beyond the original frontier cap

The background search now uses an exact horizon bound. Suppose a partial array has column-load sum $S$, largest load $M$, smallest load $m$, and $R$ rows remaining until the block horizon. Any eventual common load is at least $M$. Reaching it needs at least $M-m$ increments in one column and at least $dM-S$ total increments. The engine discards a state if $M-m>R$ or $dM-S>rR$. Any array already balanced at an earlier row can be padded to the horizon with empty rows, so this pruning preserves every diagonal coefficient emitted in the block.

The pruned and unpruned engines returned identical coefficients for all 128 rows in seven comparison runs. For example, at the 18-row horizon with six columns and row limit three, the peak state count dropped from 69,041 to 1,982. The background worker keeps its prior verified rows and revisits families that were capped in the unpruned search. If a block hits its cap, the worker can narrow the horizon to a single new row before retiring the family. Use `--prune` with the standalone Python driver to enable the same exact pruning.
