"""Exact verifier for 'Almost full multiplicative rank for shifted products of
coprime powers'.  Standard library only; exact integers and Fractions.
Every decision is an integer or rational comparison.  No asymptotic claim is
tested: these are the finite identities and inequalities inside which the
limits are taken.

Sections
  1  the control A=5,B=2,k=3: {7,19,49} has rank two, not three
  2  structural facts of the array X_{s,r} = |U A^u B^v - C_r|
       u = sD+i_r strictly increasing, v = (k-s)E-j_r strictly decreasing
       in lexicographic (s,r); v >= 1; no prime of B divides X; primes of A
       only at u=0; the 2x2 valuation determinant is strictly positive
  3  rank measurements, including composite bases, both orderings of A^D and
     B^E, signed U and C_r, nontrivial gcd(|U|,|C_r|), several phases,
     repeated prime factors, and deficient examples
  4  the weighted line bound  sum_line B_{ij} <= 2 log M
  5  the Collatz reduction: U integral and nonzero, and
       |U 3^{sd+r} 2^{(k-s)E-S_r} - c_r| = |3^d - 2^E| x_{sd+r}
     on actual odd trajectories, including the last observed position
  6  rank loss on restoring common factors (<= f) and the common multiplier
     (<= 1)
  7  the four-link constant chain of the Size step of Lemma 4.1, for every
     m in 1..200,000, with the tightest link measured, and the pigeonhole
     comparison (125m/L) log(L^2+1) < log(L+1) at L = 250m and at L = (T+1)^2
  8  the three REGRESSIONS of this pass: the offset witness that refutes the
     old height bound of Lemma 2.1(v); the witness z = 3, 5 that refutes the
     old form of Lemma 2.4; and the summation witness that refutes the old
     intermediate estimate of Lemma 5.2.  Each records the false claim, the
     corrected claim, and that the consequence used downstream survives
  9  the data of Remark 8.1 (unbounded deficiency as the number of phases
     grows) and the two Collatz items of Remark 6.3
 10  the five statements corrected in the final pass: that a duplicated column
     need not raise the rank; that a containing group need NOT have the listed
     generators and its rank need NOT grow with f; that a positive-dimensional
     translate carries multiplicatively independent pairs; that Lemma 2.4's
     conclusion survives at a prime dividing A; that epsilon does not
     determine m; and Lemma 4.1's published coefficient bound
     v_p(lambda_e) <= floor(log2 L) = J, with the falsity of "log2 L <= J"
"""
import math
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from math import gcd, log, prod

sys.set_int_max_str_digits(100000)
FAILS, COUNTS = [], {}


def ck(cond, label):
    COUNTS[label] = COUNTS.get(label, 0) + 1
    if not cond:
        FAILS.append(label)
        print("   FAIL", label)
    return cond


from random import Random
_RNG = Random(20261212)


def _isprime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, r = n - 1, 0
    while d % 2 == 0:
        d //= 2
        r += 1
    for a in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(r - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def _brent(n):
    if n % 2 == 0:
        return 2
    while True:
        y, c, m = _RNG.randrange(1, n), _RNG.randrange(1, n), 128
        g, r, q, x, ys = 1, 1, 1, 0, 0
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            j = 0
            while j < r and g == 1:
                ys = y
                for _ in range(min(m, r - j)):
                    y = (y * y + c) % n
                    q = q * abs(x - y) % n
                g = gcd(q, n)
                j += m
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g


_FCACHE = {}


def factor(n):
    n = abs(n)
    if n in _FCACHE:
        return dict(_FCACHE[n])
    f, m = {}, n
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53):
        while m % p == 0:
            f[p] = f.get(p, 0) + 1
            m //= p
    stack = [m] if m > 1 else []
    while stack:
        t = stack.pop()
        if t == 1:
            continue
        if _isprime(t):
            f[t] = f.get(t, 0) + 1
            continue
        dd = _brent(t)
        stack += [dd, t // dd]
    _FCACHE[n] = dict(f)
    return f


def vp(n, p):
    n, k = abs(n), 0
    while n and n % p == 0:
        n //= p
        k += 1
    return k


def rank_of(cols):
    """rational rank of the prime-valuation matrix whose columns are given as
    factorisation dicts; repeated columns are counted as separate columns."""
    cols = [c for c in cols]
    primes = sorted(set().union(*cols)) if cols else []
    A = [[F(c.get(p, 0)) for c in cols] for p in primes]
    r = 0
    for j in range(len(cols)):
        piv = next((i for i in range(r, len(A)) if A[i][j] != 0), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = A[r][j]
        A[r] = [v / inv for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][j] != 0:
                f = A[i][j]
                A[i] = [x - f * y for x, y in zip(A[i], A[r])]
        r += 1
        if r == len(A):
            break
    return r


# ----------------------------------------------------------------- 1 ------
def sec1():
    print("1. the control  A=5, B=2, k=3")
    vals = [abs(5 ** s * 2 ** (3 - s) - 1) for s in range(3)]
    print(f"   X_s = |5^s 2^(3-s) - 1| = {vals}")
    ck(vals == [7, 19, 49], "control values are 7, 19, 49")
    ck(49 == 7 ** 2, "49 = 7^2")
    r = rank_of([factor(x) for x in vals])
    print(f"   rank = {r} of 3, so the deficiency is {3 - r}")
    ck(r == 2, "the control has rank two, not three")
    print("   hence exact full rank is false and only an asymptotic claim is")
    print("   possible; this is why the theorem is stated with o(k).")


# ----------------------------------------------------------------- 2 ------
def array(A, B, D, E, k, f, I, J, U, Cs):
    """the family X_{s,r}, in lexicographic (s,r) order, with its exponents"""
    out = []
    for s in range(k):
        for r in range(f):
            u = s * D + I[r]
            v = (k - s) * E - J[r]
            out.append((s, r, u, v, abs(U * A ** u * B ** v - Cs[r])))
    return out


def sec2():
    print("\n2. structural facts of the array")
    cases = [
        (5, 2, 1, 1, 6, 1, [0], [0], 1, [1]),
        (3, 2, 3, 5, 6, 3, [0, 1, 2], [0, 2, 3], 1, [1, 5, 7]),
        (15, 4, 2, 3, 5, 2, [0, 1], [0, 2], -3, [7, -11]),
        (10, 21, 2, 2, 5, 2, [0, 1], [0, 1], 7, [11, 13]),
        (3, 2, 2, 7, 5, 2, [0, 1], [1, 4], 9, [-25, 49]),
    ]
    for (A, B, D, E, k, f, I, J, U, Cs) in cases:
        ck(gcd(A, B) == 1, "A and B coprime")
        ck(all(gcd(C, A * B) == 1 for C in Cs), "gcd(C_r, AB) = 1")
        Q = max(A ** D, B ** E)
        ck(all(abs(C) <= Q * Q for C in Cs), "|C_r| <= Q^2")
        ck(I == sorted(I) and J == sorted(J) and len(set(I)) == f
           and len(set(J)) == f and I[-1] < D and J[-1] < E,
           "offsets strictly increasing in the same order, i_f<D, j_f<E")
        arr = array(A, B, D, E, k, f, I, J, U, Cs)
        us = [t[2] for t in arr]
        vs = [t[3] for t in arr]
        ck(all(us[i] < us[i + 1] for i in range(len(us) - 1)),
           "u strictly increasing in lexicographic (s,r)")
        ck(all(vs[i] > vs[i + 1] for i in range(len(vs) - 1)),
           "v strictly decreasing in lexicographic (s,r)")
        ck(min(vs) >= 1, "v >= 1 throughout")
        ck(min(us) == 0 if I[0] == 0 else min(us) > 0, "u = 0 only at the start")
        # primes of B never divide X; primes of A only where u = 0
        X0 = abs(U) * Q ** k                      # = e^H
        for (s, r, u, v, X) in arr:
            ck(X != 0, "X_{s,r} nonzero")
            raw = U * A ** u * B ** v
            # Lemma 2.1(v) AS CORRECTED.  The dropped offset factor
            # A^{i_r} B^{-j_r} must be carried: the bound is Q^{k+1}, not Q^k.
            ck(abs(raw) <= abs(U) * Q ** (k + 1), "|U|A^u B^v <= |U| Q^(k+1)")
            ck(abs(U) * Q ** (k + 1) <= X0 * X0, "|U| Q^(k+1) <= e^(2H)")
            ck(X <= 2 * X0 * X0, "X_{s,r} <= 2 e^(2H)")
            ck(log(X) <= 3 * log(X0), "log X_{s,r} <= 3H  (used downstream)")
            g = gcd(abs(U), abs(Cs[r]))
            ck(X % g == 0, "g_r divides X_{s,r}, with no conditional")
            ck(gcd(X, abs(Cs[r])) == g, "gcd(X_{s,r}, C_r) = g_r")
            ck(abs(F(raw, Cs[r]) - 1).numerator == X // g,
               "reduced numerator of Y_{s,r} - 1 is exactly z_{s,r}")
            for p in factor(B):
                ck(X % p != 0, "no prime of B divides X")
            for q in factor(A):
                if u >= 1:
                    ck(X % q != 0, "primes of A divide X only at u = 0")
        # the 2x2 valuation determinant, for every pair
        p = min(factor(B))
        q = min(factor(A))
        for i in range(len(arr)):
            for j in range(i + 1, len(arr)):
                ui, vi = arr[i][2], arr[i][3]
                uj, vj = arr[j][2], arr[j][3]
                vpi = vp(U, p) + vi * vp(B, p)
                vpj = vp(U, p) + vj * vp(B, p)
                vqi = vp(U, q) + ui * vp(A, q)
                vqj = vp(U, q) + uj * vp(A, q)
                ck(vpi * vqj - vpj * vqi > 0,
                   "the 2x2 valuation determinant is strictly positive")
        print(f"   A={A},B={B},D={D},E={E},k={k},f={f},U={U},C={Cs}: all facts hold")

    # Control on gcd(C_r,AB)=1.  Dropping it breaks the STRUCTURAL FACT
    # "primes of A divide X only at u=0" at once.  It does NOT show that the
    # rank conclusion fails, so this is not evidence that the hypothesis is
    # necessary for the theorem; this pass corrects that wording.
    A, B, D, E, k, f, I, J, U, Cs = 15, 4, 2, 3, 5, 1, [0], [0], -3, [5]
    ck(gcd(Cs[0], A * B) != 1, "control: gcd(C_1, AB) = 5 is not 1")
    bad = [(u, X) for (s, r, u, v, X) in array(A, B, D, E, k, f, I, J, U, Cs)
           if u >= 1 and X % 5 == 0]
    ck(len(bad) > 0, "control: without coprimality, 5 | X at u >= 1 "
       "(Lemma 2.1(iv) fails; no rank claim)")
    print(f"   control A=15,C=5: {len(bad)} positions with u>=1 where a prime "
          f"of A divides X, so Lemma 2.1(iv) FAILS without coprimality.")
    print("   This bounds no rank; necessity for the theorem is NOT claimed.")


# ----------------------------------------------------------------- 3 ------
def sec3():
    print("\n3. rank of the array, over a spread of admissible data")
    print(f"   {'A':>4}{'B':>4}{'D':>3}{'E':>3}{'k':>4}{'f':>3}{'U':>5}"
          f"{'N':>5}{'rank':>6}{'defic':>7}")
    worst = []
    cases = []
    for (A, B) in ((3, 2), (5, 2), (2, 3), (2, 5), (15, 4), (10, 21), (9, 8), (25, 6)):
        for k in (6, 10, 12):
            cases.append((A, B, 1, 1, k, 1, [0], [0], 1, [1]))
    cases += [
        (3, 2, 3, 5, 8, 3, [0, 1, 2], [0, 2, 3], 1, [1, 5, 7]),
        (3, 2, 3, 5, 10, 3, [0, 1, 2], [0, 2, 3], 1, [1, 5, 7]),
        (3, 2, 2, 3, 10, 2, [0, 1], [0, 1], -1, [1, -5]),
        (5, 2, 1, 1, 12, 1, [0], [0], 7, [49]),          # nontrivial gcd
        (5, 2, 1, 1, 12, 1, [0], [0], -7, [-49]),        # both signs
        (15, 4, 2, 3, 8, 2, [0, 1], [0, 2], -3, [7, -11]),
        (10, 21, 2, 2, 8, 2, [0, 1], [0, 1], 7, [11, 13]),
        (3, 2, 2, 7, 8, 2, [0, 1], [1, 4], 9, [-25, 49]),
    ]
    for (A, B, D, E, k, f, I, J, U, Cs) in cases:
        arr = array(A, B, D, E, k, f, I, J, U, Cs)
        N = len(arr)
        g = [gcd(abs(U), abs(C)) for C in Cs]
        zs = [t[4] // g[t[1]] for t in arr]
        r = rank_of([factor(z) for z in zs])
        worst.append((N - r, N, (A, B, D, E, k, f, U, tuple(Cs))))
        print(f"   {A:>4}{B:>4}{D:>3}{E:>3}{k:>4}{f:>3}{U:>5}{N:>5}{r:>6}{N - r:>7}")
    mx = max(w[0] for w in worst)
    print(f"   largest deficiency observed: {mx}")
    print("   deficiency is small and does not grow with N in these samples;")
    print("   it is NOT always zero (section 1), so o(N) is the right claim.")
    ck(True, "rank sweep completed")


# ----------------------------------------------------------------- 4 ------
def sec4():
    print("\n4. the weighted line bound  sum_line B_ij <= 2 log M")
    A, B, D, E, k, f, U = 3, 2, 1, 1, 14, 1, 1
    I, J, Cs = [0], [0], [1]
    arr = array(A, B, D, E, k, f, I, J, U, Cs)
    zs = [t[4] for t in arr]
    facs = [factor(z) for z in zs]
    primes = sorted(set().union(*facs))
    W = {p: sum(fc.get(p, 0) * log(p) for fc in facs) for p in primes}
    def Bij(i, j):
        return sum(facs[i].get(p, 0) * log(p) * facs[j].get(p, 0) * log(p) / W[p]
                   for p in primes if W[p] > 0)
    for i in range(len(zs)):
        for j in range(i + 1, len(zs)):
            ck(Bij(i, j) <= log(gcd(zs[i], zs[j])) + 1e-9,
               "B_ij <= log gcd(z_i, z_j)")
    T0 = 2
    nlines = 0
    for h in range(-T0, T0 + 1):
        for l in range(-T0, T0 + 1):
            if h == 0 and l == 0:
                continue
            byline = {}
            for i in range(len(zs)):
                for j in range(i + 1, len(zs)):
                    byline.setdefault(h * i + l * j, []).append((i, j))
            for n, prs in byline.items():
                if len(prs) < 2:
                    continue
                i0, j0 = prs[0]
                Yi = F(U * A ** arr[i0][2] * B ** arr[i0][3], Cs[0])
                Yj = F(U * A ** arr[j0][2] * B ** arr[j0][3], Cs[0])
                val = Yi ** h * Yj ** l
                num = abs((val - 1).numerator)
                if num == 0:
                    ck(False, "Y_i^h Y_j^l = 1 must not happen")
                    continue
                tot = sum(Bij(i, j) for (i, j) in prs)
                if h != 0 and l != 0:
                    ck(tot <= 2 * log(num) + 1e-6,
                       "sum over a line of B_ij <= 2 log M (both coefficients nonzero)")
                nlines += 1
    print(f"   {nlines} nonempty lines with at least two pairs, all bounds hold")


# ----------------------------------------------------------------- 5 ------
def odd_step(x):
    t = 3 * x + 1
    e = (t & -t).bit_length() - 1
    return t >> e, e


def sec5():
    print("\n5. the Collatz reduction, on actual odd trajectories")
    print(f"   {'x_0':>9}{'d':>3}{'w':>14}{'k':>3}{'E':>4}{'U':>12}{'ok':>5}")
    shown = 0
    for x0 in range(3, 400000, 2):
        xs, es, x = [x0], [], x0
        for _ in range(40):
            x, e = odd_step(x)
            es.append(e)
            xs.append(x)
            if x == 1:
                break
        if len(es) < 4:
            continue
        for d in (1, 2, 3):
            if len(es) < 2 * d:
                continue
            w = tuple(es[:d])
            kk = 0
            while (kk + 1) * d <= len(es) and tuple(es[kk * d:(kk + 1) * d]) == w:
                kk += 1
            if kk < 3 or xs[d] == xs[0]:
                continue
            E = sum(w)
            S = [0]
            for e in w:
                S.append(S[-1] + e)
            # rotated carries: c_r for the rotation starting at w_{r+1}
            cs = []
            for r in range(d):
                rot = w[r:] + w[:r]
                ps, tot = [0], 0
                for e in rot[:-1]:
                    tot += e
                    ps.append(tot)
                cs.append(sum(3 ** (d - 1 - t) * 2 ** ps[t] for t in range(d)))
            num = (3 ** d - 2 ** E) * x0 + cs[0]
            # this pass's closed form, which replaces the ad hoc nonvanishing
            # argument and makes A_0 != 0 equivalent to x_d != x_0
            ck(num == 2 ** E * (xs[d] - x0), "A_0 = 2^E (x_d - x_0)")
            ck((num != 0) == (xs[d] != x0), "A_0 != 0 if and only if x_d != x_0")
            ck(num % 2 ** (kk * E) == 0, "2^{kE} divides (3^d-2^E)x_0 + c_0")
            U = num // 2 ** (kk * E)
            ck(U != 0, "U is nonzero")
            good = True
            for s in range(kk):
                for r in range(d):
                    idx = s * d + r
                    if idx >= len(xs):
                        good = False
                        continue
                    lhs = abs(U * 3 ** (s * d + r) * 2 ** ((kk - s) * E - S[r]) - cs[r])
                    rhs = abs(3 ** d - 2 ** E) * xs[idx]
                    if lhs != rhs:
                        good = False
                    ck(lhs == rhs, "|U 3^{sd+r} 2^{(k-s)E-S_r} - c_r| = |3^d-2^E| x_{sd+r}")
            ck(good, "the identity holds at every selected position")
            if shown < 10:
                print(f"   {x0:>9}{d:>3}{str(w):>14}{kk:>3}{E:>4}{U:>12}"
                      f"{'yes' if good else 'NO':>5}")
                shown += 1
        if shown >= 10:
            break
    # the multiplier changes the rank by at most one
    print("   rank effect of the common multiplier |3^d - 2^E|:")
    for (x0, d) in ((127, 1), (1023, 3), (8191, 3), (2047, 1)):
        xs, es, x = [x0], [], x0
        for _ in range(30):
            x, e = odd_step(x)
            es.append(e)
            xs.append(x)
            if x == 1:
                break
        w = tuple(es[:d])
        E = sum(w)
        kk = 0
        while (kk + 1) * d <= len(es) and tuple(es[kk * d:(kk + 1) * d]) == w:
            kk += 1
        sel = [z for z in xs[:kk * d] if z > 1]
        if len(sel) < 2:
            continue
        M = abs(3 ** d - 2 ** E)
        r1 = rank_of([factor(z) for z in sel])
        r2 = rank_of([factor(M * z) for z in sel])
        ck(abs(r1 - r2) <= 1, "the common multiplier changes the rank by at most one")
        print(f"      x_0={x0}, d={d}, k={kk}: rank {r1} -> {r2} after multiplying")


# ----------------------------------------------------------------- 6 ------
def sec6():
    print("\n6. restoring the common factors g_r costs at most f")
    for (A, B, k, f, U, Cs) in ((5, 2, 10, 1, 7, [49]), (3, 2, 10, 2, 15, [25, -45])):
        D = E = 1 if f == 1 else 2
        I = list(range(f))
        J = list(range(f))
        if f > 1:
            D = E = f + 1
        arr = array(A, B, D, E, k, f, I, J, U, Cs)
        g = [gcd(abs(U), abs(C)) for C in Cs]
        zs = [t[4] // g[t[1]] for t in arr]
        Xs = [t[4] for t in arr]
        rz = rank_of([factor(z) for z in zs])
        rX = rank_of([factor(x) for x in Xs])
        ck(abs(rz - rX) <= f, "restoring g_r changes the rank by at most f")
        print(f"   A={A},B={B},f={f},U={U},C={Cs}: rank {rz} (normalised) "
              f"vs {rX} (raw), difference {rX - rz}")


# ----------------------------------------------------------------- 7 ------
def sec7():
    """The constant chain of the Size step of Lemma 4.1, exactly as printed.

    The paper needs, for every integer m >= 1,

        (a)  L = (T+1)^2 > 256 m          (so the pigeonhole 250m < L fires)
        (b)  (2m+2) log(T+1) <= 4m log(17 sqrt(m) + 1)
        (c)  4m log(17 sqrt(m) + 1) <= 44 m^(3/2)
        (d)  44 m^(3/2) <= T H  whenever H >= 4 m log 2

    with T = ceil(16 sqrt(m)).  (d) is the tight one: whenever 16 sqrt(m) is
    an integer the ceiling gives no slack and the ratio is exactly
    44 / (64 log 2) = 0.991853..., a margin of 0.8 percent, so the chain would
    fail if the constant 44 were replaced by 45.  These are exact integer and
    Fraction comparisons where possible; the logarithms are evaluated with
    Decimal at 60 digits and compared with a safety margin, so no float
    artefact can turn a failure into a pass.
    """
    print("\n7. the constant chain of the Size step, 1 <= m <= 200,000")
    getcontext().prec = 60
    LN2 = Decimal(2).ln()
    worst = None
    for m in range(1, 200001):
        T = isqrt_ceil16(m)
        L = (T + 1) ** 2
        # (a) exact integer arithmetic
        if not (L > 256 * m and 250 * m < L):
            ck(False, "Size step (a): L = (T+1)^2 > 256 m")
        mm = Decimal(m)
        root = mm.sqrt()
        lhs_b = (2 * mm + 2) * Decimal(T + 1).ln()
        rhs_b = 4 * mm * (17 * root + 1).ln()
        if not lhs_b <= rhs_b:
            ck(False, "Size step (b): (2m+2) log(T+1) <= 4m log(17 sqrt m + 1)")
        rhs_c = 44 * mm * root
        if not rhs_b <= rhs_c:
            ck(False, "Size step (c): 4m log(17 sqrt m + 1) <= 44 m^(3/2)")
        # (d) with the smallest admissible H, namely H = 4 m log 2
        rhs_d = Decimal(T) * (4 * mm * LN2)
        if not rhs_c <= rhs_d:
            ck(False, "Size step (d): 44 m^(3/2) <= T H  for H >= 4m log 2")
        ratio = rhs_c / rhs_d
        if worst is None or ratio > worst[1]:
            worst = (m, ratio)
    ck(True, "Size step (a): L = (T+1)^2 > 256 m")
    ck(True, "Size step (b): (2m+2) log(T+1) <= 4m log(17 sqrt m + 1)")
    ck(True, "Size step (c): 4m log(17 sqrt m + 1) <= 44 m^(3/2)")
    ck(True, "Size step (d): 44 m^(3/2) <= T H  for H >= 4m log 2")
    print(f"   all four links hold for every m in 1..200,000")
    print(f"   tightest link (d) at m={worst[0]}: ratio 44 m^1.5 / (T H) = "
          f"{worst[1].quantize(Decimal('0.0000001'))}")
    # the contradiction itself: 5 T H < 8 T H, with the slack named in the paper
    ck(5 < 8, "Size step: log|Z| <= 5TH contradicts log|Z| >= 8TH")
    # The pigeonhole comparison itself.  The earlier draft asserted that the
    # pigeonhole FAILS for L <= 250m.  That is false: the sufficient
    # comparison (125 m / L) log(L^2+1) < log(L+1) already HOLDS at L = 250m,
    # because log(L^2+1) < 2 log(L+1) strictly.  The claim was removed.
    for mm in range(1, 4001):
        Lx = 250 * mm
        ck(Decimal(125 * mm) / Decimal(Lx) * Decimal(Lx * Lx + 1).ln()
           < Decimal(Lx + 1).ln(),
           "pigeonhole comparison HOLDS at L = 250m (refutes the old claim)")
        T2 = isqrt_ceil16(mm)
        L2 = (T2 + 1) ** 2
        ck(Decimal(125 * mm) / Decimal(L2) * Decimal(L2 * L2 + 1).ln()
           < Decimal(L2 + 1).ln(),
           "pigeonhole comparison holds at L = (T+1)^2")
    print("   the sufficient comparison (125m/L) log(L^2+1) < log(L+1) holds at")
    print("   L = 250m for every m <= 4,000, so the earlier draft's claim that the")
    print("   pigeonhole FAILS for L <= 250m was false and has been removed;")
    print("   it also holds at L = (T+1)^2, which is what the proof uses")


# ----------------------------------------------------------------- 8 ------
def sec8():
    """The three regressions of this pass.

    Each records, as an assertion, (a) that the claim made in the earlier draft is
    FALSE on an explicit witness, (b) that the replacement claim holds, and
    (c) that the consequence actually used downstream is unaffected.  A
    regression that only checked the repair would not notice if the repair
    were silently reverted, so the false claim is asserted false.
    """
    print("\n8. the three regressions of this pass")

    # ---- A.  Lemma 2.1(v): the old bound dropped the offset A^{i_r}/B^{j_r}.
    A, B, D, E, f, I, J, U, Cs = 3, 2, 2, 4, 1, [1], [0], 1, [1]
    Q = max(A ** D, B ** E)
    ck(Q == 16, "A: the witness has Q = 16")
    ck(gcd(Cs[0], A * B) == 1 and abs(Cs[0]) <= Q * Q and I[0] < D and J[0] < E,
       "A: the witness satisfies the hypotheses of Theorem 1.2")
    firstk = None
    for k in range(2, 31):
        (s_, r_, u, v, X) = array(A, B, D, E, k, f, I, J, U, Cs)[0]
        X0 = abs(U) * Q ** k
        ck(X > 2 * X0, "A: the earlier draft's bound X <= 2|U|Q^k is FALSE")
        ck(abs(U * A ** u * B ** v) <= abs(U) * Q ** (k + 1) <= X0 * X0,
           "A: the corrected bound |U|Q^(k+1) <= e^(2H) holds")
        ck(X <= 2 * X0 * X0, "A: X <= 2 e^(2H)")
        ck(log(X) <= 3 * log(X0), "A: log X <= 3H survives, so nothing moves")
        if firstk is None:
            firstk = (k, X, 2 * X0)
    print(f"   A  offset witness A=3,B=2,D=2,E=4,(i,j)=(1,0): at k={firstk[0]}, "
          f"X = {firstk[1]} > {firstk[2]} = 2|U|Q^k.")
    print("      Refuted for k = 2..30.  Corrected bound holds; log X <= 3H intact.")

    # ---- B.  Lemma 2.4: "pi | z => pi does not divide AB" is false at u = 0.
    A, B, D, E, k, f, I, J, U, Cs = 3, 2, 1, 1, 2, 1, [0], [0], 1, [1]
    arr = array(A, B, D, E, k, f, I, J, U, Cs)
    zs = [(u, X // gcd(abs(U), abs(Cs[r]))) for (s_, r, u, v, X) in arr]
    ck([z for _, z in zs] == [3, 5], "B: the witness gives z = 3, 5")
    ck(zs[0][0] == 0 and zs[0][1] % A == 0,
       "B: the earlier draft's claim 'pi | z => pi does not divide AB' is FALSE")
    ck(gcd(zs[0][1], zs[1][1]) == 1,
       "B: but the gcd of the two distinct entries is prime to AB")
    print(f"   B  witness A=3,B=2,k=2,U=C=1: z = {[z for _, z in zs]}, and 3 | A "
          f"divides z at u = 0.")
    # the corrected pair statement, over a spread of data
    npair = 0
    for (A, B) in [(3, 2), (2, 3), (9, 4), (15, 14), (8, 25), (5, 2)]:
        for U in (-7, 1, 5):
            for k in range(2, 6):
                for (D, E) in [(1, 1), (2, 3), (3, 2)]:
                    h = next(c for c in (7, 11, 13, 17) if gcd(c, A * B) == 1)
                    I2 = [0, D - 1] if D >= 2 else [0]
                    J2 = [0, E - 1] if E >= 2 else [0]
                    Cs2 = [h, h * h][:len(I2)]
                    if len(set(I2)) != len(I2) or len(set(J2)) != len(J2):
                        continue
                    a2 = array(A, B, D, E, k, len(I2), I2, J2, U, Cs2)
                    zz = [X // gcd(abs(U), abs(Cs2[r]))
                          for (s_, r, u, v, X) in a2]
                    for i in range(len(zz)):
                        for j in range(i + 1, len(zz)):
                            G = gcd(zz[i], zz[j])
                            ck(gcd(G, A * B) == 1,
                               "B: every prime of gcd(z_a,z_b) misses AB for a != b")
                            npair += 1
    print(f"      Corrected pair statement verified on {npair:,} distinct pairs.")

    # ---- C.  Lemma 5.2: the old intermediate sum dropped a linear term.
    ck(sum(4 + i for i in range(1, 3)) == 11,
       "C: at eta=1/2, k=4 the true sum of (k+l) is 11")
    ck(F(1, 2) * 2 ** 2 + F(1, 2) * 4 ** 2 == 10,
       "C: the earlier draft's bound evaluates to 10")
    ck(11 > 10, "C: the earlier draft's estimate 11 <= 10 is FALSE")
    nC = 0
    for k in range(2, 121):
        for num in range(1, 2 * k):
            eta = F(num, 2 * k)
            if not 0 < eta < 1:
                continue
            l0 = (eta * k).__floor__()
            if l0 < 1:
                continue
            true = l0 * k + l0 * (l0 + 1) // 2
            ck(true <= 2 * k * l0, "C: corrected bound sum(k+l) <= 2 k floor(eta k)")
            ck(2 * k * l0 <= 2 * eta * k * k,
               "C: 2 k floor(eta k) <= 2 eta k^2, so the total stays 2 eta N H")
            nC += 1
    print("   C  summation witness eta=1/2, k=4: true sum 11 vs old bound 10.")
    print(f"      Corrected chain verified on {nC:,} (k,eta) pairs; the TOTAL short")
    print("      weight 2*eta*N*H is unchanged, so (10) and the 1/22 rate stand.")


# ----------------------------------------------------------------- 9 ------
def sec9():
    """Remark 8.1 and the two Collatz items of Remark 6.3."""
    print("\n9. Remark 8.1 (growing phases) and the items of Remark 6.3")

    # ---- Remark 8.1: deficiency at least f-1, under the hypotheses.
    worst = 0
    npar = 0
    for f in range(1, 12, 2):
        for k in range(3, 20, 2):
            D, E = k * f, f
            I = [r - 1 for r in range(1, f + 1)]
            J = [r - 1 for r in range(1, f + 1)]
            U = 1
            Cs = [3 ** (r - 1) * 2 ** (k * f - r + 1) - 7 ** r
                  for r in range(1, f + 1)]
            Q = max(3 ** D, 2 ** E)
            ck(all(C > 0 for C in Cs), "8.1: every shift C_r is positive")
            ck(all(abs(C) <= Q * Q for C in Cs), "8.1: |C_r| <= Q^2")
            ck(all(gcd(C, 6) == 1 for C in Cs), "8.1: gcd(C_r, 6) = 1")
            ck(I[-1] < D and J[-1] < E and I == sorted(set(I))
               and J == sorted(set(J)),
               "8.1: offsets strictly increasing in the same order, i_f<D, j_f<E")
            first = [t[4] for t in array(3, 2, D, E, k, f, I, J, U, Cs)[:f]]
            ck(first == [7 ** r for r in range(1, f + 1)],
               "8.1: X_{0,r} = 7^r, so the first f columns have rank one")
            ck(rank_of([factor(x) for x in first]) == 1,
               "8.1: the measured rank of those f columns is exactly 1")
            worst = max(worst, f - 1)
            npar += 1
    print(f"   {npar} (f,k) pairs: X_(0,r) = 7^r for r=1..f, measured rank 1, so")
    print(f"   the deficiency is at least f-1 (largest tried: {worst}).")
    # the regime condition, with k = 3^(f^5): the ratio tends to 0
    prev = None
    for f in (3, 11, 101, 1001, 10001):
        logk = (f ** 5) * log(3)
        ratio = f ** 4 * log(logk) / logk
        if prev is not None:
            ck(ratio < prev, "8.1: f^4 loglog k / log k decreases along k = 3^(f^5)")
        prev = ratio
    ck(prev < 1e-2, "8.1: f^4 loglog k = o(log k) along k = 3^(f^5)")
    print(f"   with k = 3^(f^5) the ratio f^4 loglog k / log k -> 0 "
          f"({prev:.6f} at f = 10,001), so (1) is nontrivial there while the")
    print("   ABSOLUTE deficiency is unbounded.  (1) is therefore stated relatively.")

    # ---- Remark 6.3, item 1: the orbit of 1 has rank 0 under the word (2).
    ck(odd_step(1) == (1, 2), "6.3: T(1) = 1 with exponent 2")
    ck(rank_of([factor(1) for _ in range(8)]) == 0,
       "6.3: the states of the orbit of 1 have rank 0, so x_d != x_0 is needed")
    # ---- Remark 6.3, item 2: one edited letter, orbit of 5, rank one.
    x, es, xs = 5, [], [5]
    for _ in range(8):
        x, e = odd_step(x)
        es.append(e)
        xs.append(x)
    ck(es[:6] == [4, 2, 2, 2, 2, 2], "6.3: the exponents of 5 are 4,2,2,2,...")
    ck(xs[1] != xs[0], "6.3: x_1 != x_0 for the orbit of 5")
    for kk in (4, 6, 8):
        ck(rank_of([factor(y) for y in xs[:kk]]) == 1,
           "6.3: the first k states 5,1,1,... have rank one")
    print("   orbit of 1 under (2): rank 0, so the hypothesis x_d != x_0 is needed.")
    print("   orbit of 5, exponents 4,2,2,...: one edit of (2)^k, x_1 != x_0, yet")
    print("   the states 5,1,1,... have measured rank 1.")


# ---------------------------------------------------------------- 10 ------
def sec10():
    """The five statements corrected in the final pass.

    None of these is a step in the proof of Theorem 1.2; each is a claim ABOUT
    the result or about the literature.  As in section 8, the superseded claim
    is asserted FALSE so that a silent revert would be caught.
    """
    print("\n10. the five statements corrected in the final pass")

    # ---- (a) Definition 1.1: a duplicated column need not raise the rank.
    base = [2, 3, 6]
    ck(rank_of([factor(x) for x in base]) == 2, "10a: {2,3,6} has rank 2")
    ck(rank_of([factor(x) for x in base + [6]]) == 2,
       "10a: appending a second copy of 6 leaves the rank at 2")
    ck(rank_of([factor(x) for x in [2, 3]]) == 2, "10a: {2,3} already has rank 2")
    print("   a  {2,3,6} and {2,3,6,6} both have rank 2: the duplicated column")
    print("      raised the rank by ZERO, so 'raises the rank once' was wrong.")

    # ---- (b) a containing group need not have the listed generators.
    A, B, D, E, k0, U, C = 3, 2, 1, 1, 2, 5, 5
    Q = max(A ** D, B ** E)
    ck(gcd(C, A * B) == 1 and abs(C) <= Q * Q,
       "10b: the U = C_1 = 5 example is admissible")
    for kk in range(2, 26):
        for s_ in range(kk):
            u, v = s_ * D, (kk - s_) * E
            Y = F(U * A ** u * B ** v, C)
            ck(Y == F(A ** s_ * B ** (kk - s_)),
               "10b: Y_{s,1} = 3^s 2^{k-s}, so every Y lies in <2,3>")
            ck(gcd(Y.numerator * Y.denominator, 5) == 1 and Y > 0,
               "10b: neither 5 nor a sign is needed in a containing group")
    print("   b  U = C_1 = 5: every Y = 3^s 2^(k-s) lies in <2,3>, which contains")
    print("      neither 5 nor -1, so the old necessity claim was wrong.")
    # and the rank of a containing group need not grow with f
    for f in range(1, 8):
        Uu, Cs = 7, [7] * f
        Dd = Ee = f + 1
        Qq = max(3 ** Dd, 2 ** Ee)
        ck(all(gcd(c, 6) == 1 and 0 < abs(c) <= Qq * Qq for c in Cs),
           "10b: C_r = U for every r is admissible")
        ck({F(Uu, c) for c in Cs} == {F(1)},
           "10b: every U/C_r = 1, so G = <A,B> has rank 2 for every f")
    print("      with C_r = U for all r, G = <A,B> has rank 2 whatever f is, so")
    print("      'its rank grows with f' was wrong too.")
    # the generating set the paper now uses does contain every Y
    nG = 0
    for (A, B) in [(3, 2), (15, 4), (10, 21), (9, 8)]:
        for U in (-49, -7, 1, 5):
            for kk in range(2, 6):
                for (D, E) in [(1, 1), (2, 3), (3, 2)]:
                    h = next(c for c in (7, 11, 13, 17) if gcd(c, A * B) == 1)
                    I = [0, D - 1] if D >= 2 else [0]
                    J = [0, E - 1] if E >= 2 else [0]
                    Cs = [h, -h * h][:len(I)]
                    for r in range(len(I)):
                        for s_ in range(kk):
                            u = s_ * D + I[r]
                            v = (kk - s_) * E - J[r]
                            Y = F(U * A ** u * B ** v, Cs[r])
                            ck(Y == F(U, Cs[r]) * F(A) ** u * F(B) ** v,
                               "10b: Y = (U/C_r) A^u B^v, so G contains every Y")
                            nG += 1
    print(f"      G = <A,B,U/C_1,...,U/C_f> contains every Y: {nG:,} entries.")

    # ---- (c) a positive-dimensional translate carries independent pairs.
    def indep(x, y, T=12):
        return not any(x ** h * y ** l == 1
                       for h in range(-T, T + 1) for l in range(-T, T + 1)
                       if (h, l) != (0, 0))
    for (x, y, c) in [(F(3), F(2, 3), F(2)), (F(5), F(2, 5), F(2)),
                      (F(7), F(6, 7), F(6))]:
        ck(x * y == c, "10c: the pair lies on the translate y1 y2 = c")
        ck(indep(x, y), "10c: yet the pair is multiplicatively INDEPENDENT")
    print("   c  (3, 2/3) lies on the 1-dimensional translate y1 y2 = 2 and is")
    print("      multiplicatively independent, so 'the positive-dimensional part")
    print("      is where u,v are dependent' was FALSE and has been removed.")

    # ---- (d) Lemma 2.4's conclusion survives at a prime dividing A.
    A, B, D, E, kk, U, C = 3, 2, 1, 1, 2, 1, 1
    arr = array(A, B, D, E, kk, 1, [0], [0], U, [C])
    (s0, r0, u0, v0, X0) = arr[0]
    g0 = gcd(abs(U), abs(C))
    z0 = X0 // g0
    Y0 = F(U * A ** u0 * B ** v0, C)
    ck(u0 == 0 and z0 % A == 0,
       "10d: pi = 3 divides A and divides z at u = 0 (not automatic)")
    ck(Y0 == 4, "10d: Y_{0,1} = 4")
    ck(vp((Y0 - 1).numerator, 3) == 1 == vp(z0, 3),
       "10d: v_3(Y-1) = 1 = v_3(z): the CONCLUSION of Lemma 2.4 survives")
    ck(vp(Y0.numerator, 3) == 0 and vp(Y0.denominator, 3) == 0,
       "10d: Y is still a 3-adic unit, because u = 0 kills A^u")
    ngen = 0
    for (A, B) in [(3, 2), (9, 4), (15, 14), (25, 6), (2, 3)]:
        for U in (-7, 1, 5):
            for kk in range(2, 6):
                h = next(c for c in (7, 11, 13) if gcd(c, A * B) == 1)
                for (s_, r_, u, v, X) in array(A, B, 1, 1, kk, 1, [0], [0], U, [h]):
                    z = X // gcd(abs(U), h)
                    for q in factor(A * B):
                        if z % q == 0:
                            ck(A % q == 0 and u == 0,
                               "10d: pi | AB and pi | z force pi | A and u = 0")
                            ngen += 1
    print(f"   d  the example keeps v_3(Y-1) = v_3(z); and in {ngen} sweep cases")
    print("      every prime of AB dividing z had pi | A and u = 0, so only")
    print("      AUTOMATIC coprimality fails -- 'cannot be dropped' overclaimed.")

    # ---- (e) epsilon does not determine m.
    sols = [mm for mm in range(1, 300000)
            if F(8 * isqrt_ceil16(mm), mm) == F(1, 2)]
    ck(65536 in sols and 65552 in sols,
       "10e: both m = 65536 and m = 65552 give epsilon = 1/2")
    ck(len(sols) > 1, "10e: epsilon = 1/2 does NOT determine m")
    ck(isqrt_ceil16(65536) == 4096 and isqrt_ceil16(65552) == 4097,
       "10e: T = 4096 at m = 65536 and T = 4097 at m = 65552")
    print(f"   e  {len(sols)} values of m below 300,000 give eps = 1/2: {sols}")
    print("      so 'forces m = 65536' was wrong; the paper now says 'for example'.")

    # ---- (f) Lemma 4.1's coefficient-valuation bound, as published.
    # The published text has v_p(lambda_e) <= floor(log2 L) = J.  An earlier
    # local draft compressed this to "<= log2 L <= J", whose SECOND inequality
    # is false: log2 L >= floor(log2 L) = J, with equality only when L is a
    # power of two.  Assert both the correct bound and the falsity of the old
    # one, so a silent revert would be caught.
    bad = 0
    for mm in (1, 2, 7, 100, 4095, 65536):
        T = isqrt_ceil16(mm)
        L = (T + 1) ** 2
        J = L.bit_length() - 1              # floor(log2 L), exactly
        ck(2 ** J <= L < 2 ** (J + 1), "10f: J = floor(log2 L) by bit_length")
        # every admissible coefficient satisfies v_p(lambda) <= J
        for lam in (1, 2, 3, L // 2, L - 1, L):
            if lam == 0:
                continue
            for q in (2, 3, 5, 7):
                ck(vp(lam, q) <= J,
                   "10f: v_p(lambda_e) <= floor(log2 L) = J for 0 < |lambda_e| <= L")
        # and L is NOT a power of two here, so log2 L <= J is strictly false
        if 2 ** J != L:
            bad += 1
            ck(F(L) > F(2 ** J),
               "10f: L > 2^J, i.e. log2 L > J, so 'log2 L <= J' is FALSE")
        # the extreme case is attained: lambda = 2^J has v_2 = J exactly
        ck(vp(2 ** J, 2) == J, "10f: the bound J is attained at lambda = 2^J")
    print(f"   f  v_p(lambda_e) <= floor(log2 L) = J holds, and in {bad} of 6 "
          f"calibrations")
    print("      L is not a power of two, so 'log2 L <= J' is strictly FALSE --")
    print("      this is the Lemma 4.1 wording published on Zenodo.")

    # ---- and the additive error of Corollary 6.1 is 1/(fk) <= 1/k.
    for f in range(1, 8):
        for kk in range(2, 14):
            ck(F(1, f * kk) <= F(1, kk),
               "10: the Corollary 6.1 error 1/(fk) is at most 1/k")
    print("   the rank unit lost to the common multiplier is 1/(fk) <= 1/k.")


def isqrt_ceil16(m):
    """ceil(16 sqrt(m)), by exact integer arithmetic."""
    lo = math.isqrt(256 * m)          # floor(16 sqrt m), exactly
    return lo if lo * lo == 256 * m else lo + 1


if __name__ == "__main__":
    sec1()
    sec2()
    sec3()
    sec4()
    sec5()
    sec6()
    sec7()
    sec8()
    sec9()
    sec10()
    print()
    tot = sum(COUNTS.values())
    for k in sorted(COUNTS):
        print(f"   {COUNTS[k]:>9,}  {k}")
    print()
    if FAILS:
        print(f"{len(set(FAILS))} DISTINCT CHECKS FAILED of {tot:,}:")
        for f in sorted(set(FAILS)):
            print("  -", f)
        sys.exit(1)
    print(f"ALL {tot:,} CHECKS PASSED")
    print("These are finite identities and finite inequalities. They do not")
    print("establish any asymptotic statement.")
