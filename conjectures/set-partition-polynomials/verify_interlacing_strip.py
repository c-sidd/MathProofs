"""Check oriented consecutive interlacing in a finite low-degree strip."""

import argparse
import hashlib
import json
import os
from pathlib import Path
from time import monotonic, process_time

from research import bezout, generate_block, generate_short, positive_definite


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--first-cutoff', type=int, default=4)
    parser.add_argument('--last-cutoff', type=int, default=100)
    parser.add_argument('--output', type=Path,
                        help='result file; required for a non-default range')
    args = parser.parse_args()
    if not 4 <= args.first_cutoff <= args.last_cutoff:
        parser.error('cutoffs must be increasing and at least 4')
    baseline = Path(__file__).with_name('results') / 'interlacing_strip.json'
    if (args.first_cutoff, args.last_cutoff) != (4, 100):
        if args.output is None or args.output.resolve() == baseline.resolve():
            parser.error('a non-default range requires --output pointing to a separate file')
    output = args.output or baseline
    cpus = os.cpu_count() or 0
    if cpus < 6:
        raise RuntimeError('At least six visible CPUs are needed for the one-worker budget')
    if hasattr(os, 'nice'):
        os.nice(19)
    start, cpu_start = monotonic(), process_time()
    coverage = []
    for j in range(args.first_cutoff, args.last_cutoff + 1):
        rows = generate_short(4*j, j)
        if rows != generate_block(4*j, j):
            raise ArithmeticError(f'Coefficient recurrences disagree for j={j}')
        minimum_minor = None
        for n, (earlier, later) in enumerate(zip(rows, rows[1:])):
            passed, minors = positive_definite(bezout(later, earlier))
            if not passed:
                raise ArithmeticError(f'Strict certificate failed for j={j}, n={n}: '
                                      f'earlier={earlier}, later={later}')
            if minors:
                smallest = min(minors)
                minimum_minor = smallest if minimum_minor is None else min(minimum_minor, smallest)
        coverage.append({'j': j, 'last_later_index': 4*j, 'minimum_nonempty_minor': minimum_minor})

    result = {
        'status': 'passed',
        'pairs': sum(row['last_later_index'] for row in coverage),
        'coverage': coverage,
        'source_hashes': {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                          for name in ('verify_interlacing_strip.py', 'research.py')},
        'logical_cpus': cpus,
        'workers': 1,
        'wall_seconds': monotonic()-start,
        'cpu_seconds': process_time()-cpu_start,
    }
    output.write_text(json.dumps(result, indent=2)+'\n')
    print({key: value for key, value in result.items() if key != 'coverage'})


if __name__ == '__main__':
    main()

