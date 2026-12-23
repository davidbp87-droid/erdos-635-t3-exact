Erdős #635 — partial result (exact values for threshold t = 3; the problem
remains open in general and there is no prize).

For M(t,N) the largest admissible subset of {1,…,N} (no a < b with
b − a ≥ t and b − a dividing b), I prove

  M(3,N) = ⌈N/2⌉ + ⌈(⌊log2 N⌋ + 1)/2⌉   for 2 ≤ N ≤ 1023

(and M(3,1) = 1). Lower bound: all odds plus {2, 4, 16, 64, …}. Upper
bound: one integer program per dyadic block 4^j ≤ N < 4^{j+1} (j ≤ 4)
maximising the excess over ⌈N/2⌉ over the whole block at once, via an
even/odd-neighbour formulation proved equivalent in the README; HiGHS
returns maximum excess j+1 in each block. Independent checks: pure-Python
construction/brute-force verification (M(3,N) by exhaustive subsets for
N ≤ 22), and direct full-graph ILP values M(3,1023) = 517,
M(3,4095) = 2054, M(3,8191) = 4103, M(3,16383) = 8199, all agreeing with
the formula (single values only beyond 1023; no range claim there).

Prior exact ranges found (23 Dec 2026): N < 6t (Soriano) and 2N < 15t
(Ibáñez Sánchez), i.e. N ≤ 22 for t = 3; exact t = 2 formula to N ≤ 10,000
(Arun). No t = 3 formula/range beyond N ≤ 22 was found; priority not
claimed beyond that search.

Repository: https://github.com/davidbp87-droid/erdos-635-t3-exact

Signed: David Balsa (davidbp87@gmail.com). Publish consent: yes.
AI disclosure: produced by Muse (Meta), model Muse Spark 1.3, with
adversarial self-checks; David authorised the work/publication and did not
personally check the mathematics. Not peer reviewed.
