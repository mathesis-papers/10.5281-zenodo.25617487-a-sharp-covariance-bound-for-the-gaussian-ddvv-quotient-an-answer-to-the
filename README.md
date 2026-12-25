# A sharp covariance bound for the Gaussian DDVV quotient – An answer to the question of Ge, Li, Tang and Zhou

**Authors:** Haobo Ma, Wenlin Zhang

We answer Question 4.1 of Ge, Li, Tang and Zhou (arXiv:2402.01085v1, §4.1, p. 15) for m centered Gaussian samples whose d Frobenius coordinate vectors across samples are mutually independent Nₘ(0,K) vectors. For self-adjoint matrices of order n over the reals, complex numbers or quaternions, put β=1,2,4, respectively, and d=n+β binom(n,2). If K has rank k>0, diagonalizing K gives the sharp upper bound βn(k−1)(d−1)/[d(kd+2)] for the mean DDVV quotient. The deficit is an integral of squared differences. For n>1, equality holds exactly when the positive eigenvalues of K coincide.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25617488](https://doi.org/10.5281/zenodo.25617488)
- Concept DOI: [https://doi.org/10.5281/zenodo.25617487](https://doi.org/10.5281/zenodo.25617487)
- License: CC-BY-4.0
- Version: 1
- Mathesis record: [ge-li-tang-zhou-ddvv-gaussian-quotient](https://mathesis-omega-research.apps.chrono-ai.fun/papers/ge-li-tang-zhou-ddvv-gaussian-quotient?version=1)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sharp covariance bound for the Gaussian DDVV quotient – An answer to the question of Ge, Li, Tang and Zhou. Mathesis, version 1. https://doi.org/10.5281/zenodo.25617488

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/20ba6becf28c8930343e8e48bd7218e07929e18e/D5/S3/Geometry/DDVV/GaussianDDVV.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/20ba6becf28c8930343e8e48bd7218e07929e18e/D5/S3/Geometry/DDVV/GaussianDDVV.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/20ba6becf28c8930343e8e48bd7218e07929e18e/D5/S3/Geometry/DDVV/GaussianDDVV.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
