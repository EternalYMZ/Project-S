# Project S

**Miaozhen Yu (俞缪臻)** · [Project board](https://github.com/users/EternalYMZ/projects/1) · [Proof guide](brief.md) · [Lean source index](MODULES.md)

Project S studies Shellsort and ordered-partition sorting through information, intermediate array states, and the cost of legal movements and comparisons. This index links independently buildable Lean developments to the mathematical questions they address. The paper manuscripts are held for author review.

## Current results

- **Three passes.** The two optimized means on uniform permutations have the same leading coefficient $\kappa$ and additive error $O(n^{5/4})$. The first Janson–Knuth conjecture on the absolute error holds for the actual final insertion pass, with a full Lean proof. [Quantitative proofs and theorem index](https://github.com/EternalYMZ/Optimal-mean-costs-of-three-pass-Shellsort/tree/f03e63288fade4470151e883aae44dfd6a7edf57/audit/p01-paper)
- **The signed Janson–Knuth inequality.** An internal computer-assisted argument covers every length and every ordered positive coprime pair. Lean proves the signed bound at every length when either gap is 2, strictness at second gap 3 for coprime first gaps at least 2, and the reduction to first gaps below $2^{70}$. The full all-parameter Lean proof and external review remain pending. [Signed proof and replay](https://github.com/EternalYMZ/Three-pass-Shellsort-inversion-error/tree/f4df192a42234801345ba4cea20a870f2dffe198/research/janson-knuth) · [Numerical release](https://github.com/EternalYMZ/Three-pass-Shellsort-inversion-error/releases/tag/jk2-audit-2026-12-05)
- **Unrestricted four-pass bounds.** For every predetermined table the analytical lower bound on each mean is $\Omega(n^{29/21}/(\ln n)^{2/21})$. An explicit table attains $O(n^{25/18})$ mean cost for every sufficiently large input length. The matching unrestricted $25/18$ exponent remains a candidate. [Upper construction, lower bound and reproducibility](https://github.com/EternalYMZ/Four-pass-Shellsort-bounds/tree/9ac02e6fd6e020715f2cdb9a0b277dc66c9ebda4/research/unrestricted)
- **Four passes with a common divisor.** For the family $(dH,dG,d,1)$, the optimal mean coefficient lies strictly between $0.5867418$ and $0.5867796$ for both counters. Every sufficiently large exact minimizer in this family uses $d=2$. [Exact finite decomposition, asymptotic optimization and replay](https://github.com/EternalYMZ/Four-pass-Shellsort-bounds/tree/e72fe5ca22ac1bfd6a0b8de3e39b7a30b0ee4956/certificates/divisor-family)
- **Growing pass counts.** With a predetermined table chosen from $n$ alone, ordinary linear-insertion Shellsort has optimal uniform mean comparison order $\Theta(n\log n)$. The analytical random-table and selection results specify separately where the expectation is taken and which costs are counted. [P04 guarantees](https://github.com/EternalYMZ/Optimal-mean-comparisons-in-Shellsort) · [P09 table generation and billion-key certificates](https://github.com/EternalYMZ/Shellsort-gap-table-generation)
- **Checkpoint composition.** The playground includes a hybrid Shell implementation with the same prescribed checkpoints, linear auxiliary storage and the exact minimum number of whole-record main-array writes between consecutive checkpoints. [Code, trace checker and measurements](playground/checkpoint-composition/)

The [earlier signed-deficit note](research/2026-11-26/signed-deficit.md) gives the leading coefficient as $h,g$ grow and $n/(hg^2)\to\infty$. The [November proof summary](research/2026-11-26/janson-knuth.md) records the preceding critical-window results.

The [November 25 research update](research/2026-11-25/README.md) traces the new three-pass constants, four-pass lower bounds, random-table guarantees and billion-key certificates to their proofs, Lean statements and replay programs.

The [November 26 proof update](research/2026-11-26/README.md) identifies the best noncoprime three-pass divisor, gives the exact cost of a scale error, and links weighted-menu contraction and shared-sample validation for many-pass tables.

The periodic-gap classification now identifies the exact optimal coefficient and mandatory gaps for parity restrictions and nested divisor exceptions. Its sampler computes an achievable coefficient for arbitrary finite modifications. The three-pass optimum has additive error $O(n^{5/4})$ for both real cost counters. [Results, assumptions and proof releases](research/2026-11-26/periodic-catalogues.md)

The [evening intake](research/2026-11-25/evening-intake.md) integrates the rank-bucket approximation and its counterexamples, the fixed-table fourth-pass certificates, and the occupancy and record-moment results.

## Formal releases

The revision links point to fixed snapshots. Each repository README identifies its model and the scope of its formalization.

| Paper | Repository | Formal scope | Revision |
|---|---|---|---|
| P00 | [Chain-displacement-in-Shellsort](https://github.com/EternalYMZ/Chain-displacement-in-Shellsort) | Single-pass chain displacement and execution identities. | [5fb623d](https://github.com/EternalYMZ/Chain-displacement-in-Shellsort/tree/5fb623d6bdecbe97c41c97be6dbfc509de7022f2) |
| P01 | [Optimal-mean-costs-of-three-pass-Shellsort](https://github.com/EternalYMZ/Optimal-mean-costs-of-three-pass-Shellsort) | Sharp three-pass coefficient for shifts and comparisons, fixed-divisor limits, all optimal-order families, the compact set of optimal shapes, the cost penalty for every noncoprime table, and the four-pass divisor optimum. | [62efd13](https://github.com/EternalYMZ/Optimal-mean-costs-of-three-pass-Shellsort/tree/62efd13cfec48ef73df7a4085c615fd7210202fa) |
| P02 | [Three-pass-Shellsort-inversion-error](https://github.com/EternalYMZ/Three-pass-Shellsort-inversion-error) | True final-pass arc identities, the signed bound on complete small-gap families, a finite first-gap reduction, and the all-parameter computer-assisted proof. | [f4df192](https://github.com/EternalYMZ/Three-pass-Shellsort-inversion-error/tree/f4df192a42234801345ba4cea20a870f2dffe198) |
| P03 | [Four-pass-Shellsort-bounds](https://github.com/EternalYMZ/Four-pass-Shellsort-bounds) | Exact fiber packing and the joint cost of common-divisor tables. The $25/18$ all-table bound remains a candidate. The separate analytical $29/21$ lower bound has a logarithmic loss. | [9ac02e6](https://github.com/EternalYMZ/Four-pass-Shellsort-bounds/tree/9ac02e6fd6e020715f2cdb9a0b277dc66c9ebda4) |
| P04 | [Optimal-mean-comparisons-in-Shellsort](https://github.com/EternalYMZ/Optimal-mean-comparisons-in-Shellsort) | Optimal uniform mean comparisons for predetermined tables. New results cover menu density, legality, endpoint costs, a finite range of spectral contraction and selection for prescribed input laws under a supplied bound. | [cdebfde](https://github.com/EternalYMZ/Optimal-mean-comparisons-in-Shellsort/tree/cdebfde060e7b1753f97db558eea701edf94b994) |
| P05 | [Four-pass-Shellsort-reachability](https://github.com/EternalYMZ/Four-pass-Shellsort-reachability) | Slot potentials, checkpoint capacity and a finite example. The four-pass separation awaits formalization. | [b44e088](https://github.com/EternalYMZ/Four-pass-Shellsort-reachability/tree/b44e08885ac29252d355c41c9739a66d8006c763) |
| P06 | [Two-stage-partition-sorting](https://github.com/EternalYMZ/Two-stage-partition-sorting) | Threshold contraction for ordered blocks, exact trajectory discrepancy and target footrule identities. The general two-stage cost theorem awaits a formal proof. | [652acff](https://github.com/EternalYMZ/Two-stage-partition-sorting/tree/652acff644d8d5c38edf1be36370d43bf45e11e0) |
| P07 | [Rank-informed-pair-sorting](https://github.com/EternalYMZ/Rank-informed-pair-sorting) | Exact exchange identities and the uniform mean movement formula for a prescribed disjoint pair layer, with optimal spans at fixed pair count. | [7b206a1](https://github.com/EternalYMZ/Rank-informed-pair-sorting/tree/7b206a14a865b162e1f052b783158441c69b6fd5) |
| P08 | [Shellsort-checkpoint-writes](https://github.com/EternalYMZ/Shellsort-checkpoint-writes) | The exact minimum number of whole-record main-array writes for prescribed checkpoints when target records are available. | [a0e713e](https://github.com/EternalYMZ/Shellsort-checkpoint-writes/tree/a0e713efd40435fae08e71c5aa87ae3d26b195ab) |
| P09 | [Shellsort-gap-table-generation](https://github.com/EternalYMZ/Shellsort-gap-table-generation) | Gap selection, pruning and bounds on insertion records given two true moments. Uniform seven/eight-pass and fixed-table fourth-pass bounds have analytical proofs with replayable rational certificates. | [556c10e](https://github.com/EternalYMZ/Shellsort-gap-table-generation/tree/556c10ecad36993ea39375b46be81b2355477d98) |
| P10 | [Two-large-gaps-in-Shellsort](https://github.com/EternalYMZ/Two-large-gaps-in-Shellsort) | Unique minimum mean key comparisons over the full class n > h > g ≥ ceil(n/2) for n ≥ 237, with a counterexample to the formula at n = 236. | [8466e70](https://github.com/EternalYMZ/Two-large-gaps-in-Shellsort/tree/8466e7054142535ab853b1775b576ba33d50642e) |
| P11 | [Rank-windows-in-Shellsort](https://github.com/EternalYMZ/Rank-windows-in-Shellsort) | Prefix structure, next-pass comparisons under read/influence bounds, and finite rank-window lemmas. The full analytical rank-window claim is outside these statements. | [7a4acae](https://github.com/EternalYMZ/Rank-windows-in-Shellsort/tree/7a4acae92f76f17739322cf10d479171ab4a8ea8) |

[Repository setup record](https://github.com/EternalYMZ/Optimal-mean-costs-of-three-pass-Shellsort/issues/1).

## Playground and current results

[Engineering playground](playground/) · [Eight-pass billion-key measurements](playground/eight-pass/) · [Pair-layer cache layout](playground/layout/) · [Finite comparison certificates](https://github.com/EternalYMZ/Optimal-mean-comparisons-in-Shellsort/tree/main/certificates)

The paper repositories now include their English proof guides. New Lean sources cover exact fiber packing (P03), ordered-block contraction and cancellation (P06), disjoint pair-layer costs (P07), and the unique winner over the full two-large-gap class for n ≥ 237 (P10). The [seven-pass entropy proof](https://github.com/EternalYMZ/Optimal-mean-comparisons-in-Shellsort/blob/7041c672477840b81d4b407fde22f86d694d53fe/certificates/seven-pass-proof.md) and its rational certificate exclude every schedule of seven or fewer passes from the under-50-billion target at n = 1,000,000,000. The playground gives per-pass counts for two completed runs of a predetermined eight-pass schedule.

## Acknowledgments

The author thanks OpenAI's ChatGPT and Codex for assistance in exploring derivations, organizing proofs, checking references, and writing programs for the finite computations.

[Fixed-size Shellsort and Rust ipnsort experiments](playground/rust-sorting/) include standalone kernels, paired measurements and exact comparison checks.
