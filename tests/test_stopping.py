"""Certified stopping: the fast stop-point functions must agree with a record-by-record brute force."""
import math
import sys
from pathlib import Path

import numpy as np
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from cardiotitan.stopping import p_value, random_stop, ranked_stop  # noqa: E402

ALPHA = 0.05


def exact_p(k, N, K, n):
    if K > N:
        return 0.0
    return sum(math.comb(K, i) * math.comb(N - K, n - i) for i in range(0, k + 1)) / math.comb(N, n)


def k_h0(r, r_al, target):
    return math.floor(r / target - r_al + 1e-9) + 1


def test_p_value_matches_exact_combinatorics():
    for k, N, K, n in [(0, 100, 1, 95), (0, 100, 1, 96), (1, 60, 3, 40), (2, 50, 4, 30)]:
        assert p_value(k, N, K, n) == pytest.approx(exact_p(k, N, K, n), abs=1e-10)


def test_p_value_is_zero_when_hypothesis_is_impossible():
    assert p_value(0, 3, 4, 1) == 0.0


def test_few_includes_need_nearly_the_whole_remainder():
    n_read, found = random_stop(N=1000, positions=[], r_al=10, target=0.95)
    assert (n_read, found) == (951, 10)          # p = 1 - n/1000 < 0.05 first at n = 951


def test_random_stop_matches_brute_force():
    rng = np.random.default_rng(1)
    for _ in range(300):
        N = int(rng.integers(1, 120)); m = int(rng.integers(0, min(N, 8) + 1)); r_al = int(rng.integers(0, 60))
        target = float(rng.choice([0.8, 0.95, 0.98]))
        pos = sorted((rng.choice(N, m, replace=False) + 1).tolist())
        want = (N, r_al + m)
        for n in range(1, N + 1):
            k = sum(p <= n for p in pos)
            if exact_p(k, N, k_h0(r_al + k, r_al, target), n) < ALPHA:
                want = (n, r_al + k); break
        got = random_stop(N, pos, r_al, target)
        if r_al and k_h0(r_al, r_al, target) > N:
            want = (0, r_al)                     # target already certain before any draw
        assert got == want, (N, pos, r_al, target)


def test_ranked_stop_matches_brute_force_over_all_suffixes():
    rng = np.random.default_rng(2)
    for _ in range(200):
        total = int(rng.integers(1, 90)); m = int(rng.integers(0, min(total, 9) + 1))
        pos = sorted((rng.choice(total, m, replace=False) + 1).tolist())
        target = float(rng.choice([0.8, 0.95]))
        labels = [1 if i in pos else 0 for i in range(1, total + 1)]
        want = (total, m)
        for i in range(1, total + 1):
            r = sum(labels[:i]); best = 1.0
            for n in range(1, i + 1):
                k = sum(labels[i - n:i])
                best = min(best, exact_p(k, total - (i - n), k_h0(r, r - k, target), n))
            if best < ALPHA:
                want = (i, r); break
        assert ranked_stop(total, pos, target) == want, (total, pos, target)
