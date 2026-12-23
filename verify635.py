#!/usr/bin/env python3
"""Pure-Python checks for Erdős #635, t=3. No solver dependency."""
import itertools, math

def admissible(A, t=3):
    A = sorted(A)
    return all(not (b - a >= t and b % (b - a) == 0)
               for a, b in itertools.combinations(A, 2))

def formula(N):
    if N < 2: return N
    return (N + 1) // 2 + math.ceil((N.bit_length() - 1 + 1) / 2)

def construction(N):
    odds = [n for n in range(1, N + 1) if n % 2 == 1]
    powers = [2] if N >= 2 else []
    p = 4
    while p <= N:
        powers.append(p); p *= 4
    return sorted(set(odds + [p for p in powers if p <= N]))

def brute(N, t=3):
    best = 0
    for mask in range(1 << N):
        A = [i + 1 for i in range(N) if mask >> i & 1]
        if len(A) > best and admissible(A, t):
            best = len(A)
    return best

if __name__ == "__main__":
    # construction attains the formula for every N <= 4095 (checked directly)
    for N in range(1, 4096):
        assert len(construction(N)) == formula(N), N
    assert admissible(construction(4095))
    print("construction: |A|=formula(N) for 1<=N<=4095; admissible at N=4095 (hence all smaller N)")
    # edge equivalence: forbidden iff {kd,(k+1)d}, d>=3
    for a in range(1, 300):
        for b in range(a + 1, 300):
            forb = b - a >= 3 and b % (b - a) == 0
            alt = (b - a >= 3 and math.gcd(a, b) == b - a)
            assert forb == alt, (a, b)
    print("edge equivalence gcd(a,b)=b-a checked for 1<=a<b<300")
    # brute force small N
    vals = [brute(N) for N in range(1, 23)]
    assert vals == [formula(N) for N in range(1, 23)], vals
    print("brute force M(3,N)=formula(N) for 1<=N<=22:", vals)
    print("formula checkpoints:", {N: formula(N) for N in [63,255,511,1023,4095,8191,16383]})
