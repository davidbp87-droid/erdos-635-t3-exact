# Erdős Problem #635, threshold t = 3: exact maximum for N ≤ 1023

**Partial result. This does not solve Erdős #635 and there is no prize.**
Problem #635 (part (i), the exact maximum; part (ii), the half-density
bound, was resolved earlier) remains open in general. Signed: David Balsa
<davidbp87@gmail.com>. Produced with AI assistance (Muse, Meta); not peer
reviewed. David authorised the work and publication and did not personally
check the mathematics.

## Statement

For fixed `t ≥ 1`, a set `A ⊆ {1,…,N}` is *admissible* if whenever
`a < b` are in `A` and `b − a ≥ t`, the difference `b − a` does not divide
`b`. Let `M(t,N)` be the largest size of an admissible set. Erdős asked how
large `M(t,N)` can be.

A pair `a < b` is forbidden iff `{a,b} = {kd, (k+1)d}` for some `k ≥ 1`,
`d ≥ t`, equivalently iff `b − a ≥ t` and `gcd(a,b) = b − a`. (If
`d = b − a` divides `b` it divides `a = b − d`, so `gcd(a,b) ≥ d`, and
`gcd(a,b) ≤ b − a` always; the converse is immediate.) So `M(t,N)` is the
independence number of the graph with those edges. Odd vertices form an
independent set (an odd–odd difference is even and cannot divide an odd
number), giving `M(t,N) ≥ ⌈N/2⌉`.

## Result

For `2 ≤ N ≤ 1023`,

```
M(3,N) = ⌈N/2⌉ + ⌈(⌊log2 N⌋ + 1)/2⌉,
```

and `M(3,1) = 1`. Equivalently the excess
`M(3,N) − ⌈N/2⌉` equals `j+1` for `4^j ≤ N < 4^{j+1}`, `j = 0,…,4`.

Additionally, direct full-graph ILP gives the single values
`M(3,4095) = 2054`, `M(3,8191) = 4103`, `M(3,16383) = 8199`, each agreeing
with the same formula (excess 6, 7, 7). No claim is made for all `N` in
those ranges, and none for all `N`: the analogous "free even" identity is
known to fail in general at very large parameters, so the formula above is
asserted only where proved here.

## Lower bound (construction, all N)

Take all odd numbers together with `{2} ∪ {4^k : k ≥ 1}` intersected with
`[1,N]`. A power of two has no odd neighbour: `gcd(2^s, y) = 1` for odd
`y`, while a forbidden pair needs `gcd = difference ≥ 3`. Among the chosen
powers: `(2,4)` has difference `2 < 3`; `(2,4^k)`, `k ≥ 2`, has
`gcd = 2 ≠ 4^k − 2`; `(4^a,4^b)`, `1 ≤ a < b`, has `gcd = 4^a` and
difference `4^a(4^{b−a} − 1) ≠ 4^a`. So the set is admissible. Its excess
over `⌈N/2⌉` is `1 + #{k ≥ 1 : 4^k ≤ N} = j+1` for `4^j ≤ N < 4^{j+1}`
(`j ≥ 0`, `N ≥ 2`), which equals `⌈(⌊log2 N⌋+1)/2⌉` since
`⌊log2 N⌋ ∈ {2j, 2j+1}` there.

## Upper bound (one ILP per dyadic block)

Fix `j` and `B = 4^{j+1} − 1`. We maximise the excess over all
`N ∈ [4^j, B]` simultaneously with the following integer program
(`solve635.py`, function `block`). Variables: `e_x ∈ {0,1}` for even
`x ≤ B` (chosen evens), `o_y ∈ {0,1}` for odd `y ≤ B` (odd neighbours of
chosen evens, counted only up to the cutoff), and a decreasing prefix
`w_1 ≥ w_2 ≥ … ∈ {0,1}` with `w_{4^j/2} = 1` (for `j ≥ 1`), where
`M = Σw_m` will be `⌈N/2⌉`. Constraints:

- `e_a + e_b ≤ 1` for every even–even forbidden pair `{a,b}`;
- triple-clique cuts `e_{2md} + e_{(2m+1)d} + e_{(2m+2)d} ≤ 1` (`d` even,
  `d ≥ 4`; these three are pairwise forbidden) and path cuts
  `Σ_{multiples of d} e ≤ ⌈count/2⌉` (`d` even) — valid strengthenings;
- `e_x ≤ w_{x/2}` (a chosen even `x` forces `x ≤ N`, i.e. `x/2 ≤ ⌈N/2⌉`);
- `o_y ≤ w_{(y+1)/2}` and `o_y ≥ e_x + w_{(y+1)/2} − 1` for every
  odd–even forbidden pair `{x,y}`.

Objective: maximise `Σe_x − Σo_y`.

*This optimum is exactly the maximum excess in the block.* Given
admissible `A ⊆ [1,N]`, `N` in the block, set `e` from `A`'s evens, `w`
the prefix of length `⌈N/2⌉`, and `o_y = 1` iff `y ≤ N` is an odd
neighbour of a chosen even. This is feasible, and its objective is
`|A ∩ evens| − |odd neighbours of A ∩ evens within [1,N]| ≥ |A| − ⌈N/2⌉`,
because `A`'s odds lie among the `⌈N/2⌉` odds up to `N` minus those
neighbours. Conversely, given a feasible solution with `M = Σw_m ≥ 1`,
take `N = min(2M, B)` (so `⌈N/2⌉ = M` and `N ≥ 4^j`) and
`A = {chosen evens} ∪ {odd y ≤ N : o_y = 0}`. Then `A` is admissible:
even–even by the pair constraints, odd–odd always, and an odd neighbour
`y ≤ N` of a chosen even has `o_y = 1`, so is excluded. Its excess is
exactly the objective. (For `j = 0` the same holds with `M ≥ 1` at any
optimum of value `≥ 1`; `N = 1` is checked directly.)

HiGHS (via `highspy`, one thread, `mip_abs_gap = 0.5` — enough because the
objective is integer-valued, so a dual bound below `optimum + 0.5` excludes
any larger integer value) returns, for `j = 0,…,4`, maximum excess
`1, 2, 3, 4, 5` respectively. See `logs/blocks.log`. Together with the
construction this proves the formula for `2 ≤ N ≤ 1023`.

## Independent checks (`verify635.py`, pure Python)

- Construction admissible at `N = 4095` (hence all smaller `N`) and of
  formula size for every `1 ≤ N ≤ 4095`.
- Edge equivalence `forbidden ⟺ gcd(a,b) = b − a ≥ 3` checked pair by pair
  for `a < b < 300`.
- Brute force over all subsets: `M(3,N)` equals the formula for
  `1 ≤ N ≤ 22`.
- The checkpoint values above use a *different* formulation (direct
  full-graph ILP, `solve635.py checkpoint`), agreeing with the formula at
  `N = 4095, 8191, 16383` and with the block result at `N = 1023`
  (excess 5, `M(3,1023) = 517`).

## Relation to prior work / novelty caveat

As of 23 December 2026, the recorded exact results we found are: an exact
formula for all `N < 6t` (Soriano, 20 Dec 2026, Lean-checked; VERIFIED by
Erdős Problem a Day), extended by a computer-assisted formula to
`2N < 15t` (Ibáñez Sánchez, 21 Dec 2026, PARTIAL) — for `t = 3` these cover
only `N ≤ 22`; the exact `t = 2` formula
`M(2,N) = ⌈N/2⌉ + ⌈⌊log2 N⌋/2⌉` certified to `N ≤ 10,000` (Arun, Dec
2026); and exact values at scattered parameters (e.g. ratio `t/N = 1/7`).
We found no `t = 3` formula or exact range beyond `N ≤ 22` in web searches
on 23 December 2026; that is a search result, not a proof of priority, and
corrections are welcome. The general problem, the exact excess for fixed
`t ≥ 3` as `N → ∞`, and whether the `t = 3` formula persists for all `N`
remain open.

## Reproduce

```
pip install highspy
python3 verify635.py            # pure-Python checks, ~1 min (brute force)
python3 solve635.py 0 1 2 3 4   # dyadic blocks; j=4 took ~30 s here
python3 solve635.py checkpoint 4095 8191 16383
```
