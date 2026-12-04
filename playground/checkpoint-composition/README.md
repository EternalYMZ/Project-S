# Sorting while preserving checkpoints

These Python routines implement three kinds of prescribed array state: nested partitions, arbitrary ordered partitions, and a Shell gap schedule combining powers of two with \(2\cdot3^j\). Each implementation can report its actual intermediate arrays. The Shell implementation reuses an earlier chain ordering to merge at most three streams per chain, and it writes each changed main-array slot once between checkpoints. It uses linear auxiliary space.

Run `python -B verify_composition.py` from this directory with Python 3.10 or newer. The checker exhausts 5,287 small nested layouts, compares 5,560 arbitrary-partition trajectories, and checks 46,354 Shell trajectories against ordinary linear insertion at every checkpoint. Use `--timing` to repeat the timing experiment.

At \(n=4096\), the table below reports the key comparisons and whole-record main-array assignments for each of four inputs. The shuffle is one predetermined seeded input.

| Input | Linear-insertion comparisons | Hybrid comparisons | Linear-insertion writes | Hybrid writes |
|---|---:|---:|---:|---:|
| Sorted | 67,449 | 8,190 | 0 | 0 |
| Adjacent pairs swapped | 69,496 | 12,285 | 4,096 | 4,096 |
| Interleaved high and low ranks | 2,165,624 | 18,426 | 2,100,224 | 4,096 |
| Seeded shuffle | 159,296 | 92,734 | 116,594 | 42,857 |

In the original Python timing, the hybrid took 25.726 ms on the seeded shuffle and linear insertion took 14.508 ms. The hybrid paid for allocating and merging index streams. Both algorithms ordered Python record references. [Implementation](composition_sort.py) · [Independent trace checker](verify_composition.py)
