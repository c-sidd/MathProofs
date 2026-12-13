"""Exploratory finite phase sums. Requires NumPy. No rigorous zero isolation."""
import math

import numpy as np


def run(scale, samples, rng):
    m = np.arange(1, 64*scale, 2, dtype=np.int64)
    circle = 0.5*np.exp(2j*np.pi*np.arange(128)/128)
    z = (1+circle)/(1-circle)
    coeff = scale*(-1j)**(((m-1)//2) % 4)/m**1.5
    matrix = coeff[:, None]*np.exp(-((scale/m)**2)[:, None]*z)
    result = []
    for start in range(0, samples, 100):
        size = min(samples-start, 100)
        whole = rng.integers(0, 2**60, (size, 1), dtype=np.int64)
        fraction = rng.random((size, 1))
        # Reduce before conversion to float. All m share the same sampled time.
        phase = np.exp(2j*np.pi*((whole % (m*m))+fraction)/(m*m))
        values = phase @ matrix
        result.append(values)
    values = np.vstack(result)

    def count(row):
        increments = np.angle(np.roll(row, -1, axis=1)/row)
        return np.rint(increments.sum(axis=1)/(2*np.pi)).astype(int)

    fine = count(values)
    coarse = count(values[:, ::2])
    print(f"N={scale}, empty={np.mean(fine == 0):.5f}, mean={fine.mean():.5f}, "
          f"mesh disagreements={np.count_nonzero(fine != coarse)}/{samples}")


if __name__ == "__main__":
    generator = np.random.default_rng(49193)
    print("Limiting empty probability:", math.prod(1-0.25**k for k in range(1, 40)))
    for n in (8, 32, 128, 256):
        run(n, 2000, generator)
