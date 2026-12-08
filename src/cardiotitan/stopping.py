"""Hypergeometric stopping test (Callaghan and Muller-Hansen 2020, Syst Rev 9:273).

H0: recall is below the target. Screening stops when p < alpha. Positions are 1-based places of the includes in a reading order.
"""
import math
from functools import lru_cache

from scipy.stats import hypergeom


def p_value(k, N, K, n):
    """P(X <= k) for n draws from N records of which K are includes; 0 when K includes cannot fit in N."""
    return 0.0 if K > N else float(hypergeom.cdf(k, N, K, n))


def _k_h0(r, r_before, target):
    """Fewest includes in the sampled population that would put recall below the target."""
    return math.floor(r / target - r_before + 1e-9) + 1


@lru_cache(maxsize=None)
def _first_n(k, N, K, alpha):
    """Smallest sample size n >= k with p < alpha (p falls as n grows)."""
    if K > N:
        return k
    lo, hi = k, N
    while lo < hi:
        mid = (lo + hi) // 2
        if p_value(k, N, K, mid) < alpha - 1e-12:      # p exactly at alpha must not stop, despite rounding
            hi = mid
        else:
            lo = mid + 1
    return lo


def random_stop(N, positions, r_al, target, alpha=0.05):
    """Random-order draw of N unread records after r_al includes were found. Returns (records drawn, includes found in all)."""
    edges = [0, *positions, N + 1]
    for k in range(len(positions) + 1):
        n = max(_first_n(k, N, _k_h0(r_al + k, r_al, target), alpha), edges[k])
        if n < edges[k + 1] and n <= N:
            return n, r_al + k
    return N, r_al + len(positions)


def ranked_stop(total, positions, target, alpha=0.05):
    """Ranked order, treating each final run of records read as a random sample. Returns (records read, includes found)."""
    edges = [0, *positions, total + 1]
    for r in range(len(positions) + 1):
        start = max(edges[r], 1)
        best = None
        for k in range(r + 1):
            q = edges[r - k]                     # the longest run holding k includes starts just after this include
            i = max(q + max(1, _first_n(k, total - q, _k_h0(r, r - k, target), alpha)), start)
            best = i if best is None else min(best, i)
        if best < edges[r + 1] and best <= total:
            return best, r
    return total, len(positions)
