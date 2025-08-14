import random
import time
from typing import Callable, List, Tuple
import pandas as pd
import matplotlib.pyplot as plt


def _insertion_sort(arr, lo, hi):
    for i in range(lo + 1, hi + 1):
        key = arr[i]
        j = i - 1
        while j >= lo and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key


def _hoare_partition(arr, lo, hi, pivot_value):
    i = lo - 1
    j = hi + 1
    while True:
        i += 1
        while arr[i] < pivot_value:
            i += 1
        j -= 1
        while arr[j] > pivot_value:
            j -= 1
        if i >= j:
            return j
        arr[i], arr[j] = arr[j], arr[i]


def _quicksort_iterative(arr, lo, hi, pivot_selector, cutoff=32):
    stack = [(lo, hi)]
    while stack:
        lo, hi = stack.pop()
        if lo >= hi:
            continue
        if hi - lo + 1 <= cutoff:
            _insertion_sort(arr, lo, hi)
            continue
        p_idx = pivot_selector(arr, lo, hi)
        pivot_value = arr[p_idx]
        m = _hoare_partition(arr, lo, hi, pivot_value)
        if m - lo < hi - (m + 1):
            if m + 1 < hi:
                stack.append((m + 1, hi))
            if lo < m:
                stack.append((lo, m))
        else:
            if lo < m:
                stack.append((lo, m))
            if m + 1 < hi:
                stack.append((m + 1, hi))


def deterministic_quick_sort(arr, pivot_rule="middle"):
    a = list(arr)
    n = len(a)
    if n <= 1:
        return a
    if pivot_rule == "first":
        selector = lambda arr, lo, hi: lo
    elif pivot_rule == "last":
        selector = lambda arr, lo, hi: hi
    else:
        selector = lambda arr, lo, hi: (lo + hi) // 2
    _quicksort_iterative(a, 0, n - 1, selector)
    return a


def randomized_quick_sort(arr):
    a = list(arr)
    n = len(a)
    if n <= 1:
        return a
    selector = lambda arr, lo, hi: random.randint(lo, hi)
    _quicksort_iterative(a, 0, n - 1, selector)
    return a


def benchmark_algorithms(
    sizes, repeats=5, seed=42, low=-(10**9), high=10**9, deterministic_rule="middle"
):
    random.seed(seed)
    rows = []
    for n in sizes:
        base_arrays = [
            [random.randint(low, high) for _ in range(n)] for __ in range(repeats)
        ]
        times_det = []
        for r in range(repeats):
            arr = list(base_arrays[r])
            t0 = time.perf_counter()
            out = deterministic_quick_sort(arr, pivot_rule=deterministic_rule)
            t1 = time.perf_counter()
            assert out == sorted(arr)
            times_det.append(t1 - t0)
        times_rand = []
        for r in range(repeats):
            arr = list(base_arrays[r])
            t0 = time.perf_counter()
            out = randomized_quick_sort(arr)
            t1 = time.perf_counter()
            assert out == sorted(arr)
            times_rand.append(t1 - t0)
        rows.append(
            {
                "n": n,
                "deterministic_mean_s": sum(times_det) / repeats,
                "deterministic_std_s": (
                    sum((t - (sum(times_det) / repeats)) ** 2 for t in times_det)
                    / repeats
                )
                ** 0.5,
                "randomized_mean_s": sum(times_rand) / repeats,
                "randomized_std_s": (
                    sum((t - (sum(times_rand) / repeats)) ** 2 for t in times_rand)
                    / repeats
                )
                ** 0.5,
                "repeats": repeats,
                "pivot_rule": deterministic_rule,
            }
        )
    df = pd.DataFrame(rows).sort_values("n").reset_index(drop=True)
    print(df.to_string(index=False))
    plt.figure()
    plt.plot(
        df["n"], df["deterministic_mean_s"], marker="o", label="Deterministic (mean)"
    )
    plt.plot(df["n"], df["randomized_mean_s"], marker="o", label="Randomized (mean)")
    plt.xlabel("Array size (n)")
    plt.ylabel("Time (seconds)")
    plt.title("QuickSort Performance: Deterministic vs Randomized")
    plt.legend()
    plt.tight_layout()
    plt.savefig("quicksort_benchmark.png", dpi=150)
    df.to_csv("quicksort_benchmark.csv", index=False)
    print("\nSaved: quicksort_benchmark.png, quicksort_benchmark.csv")


if __name__ == "__main__":
    sizes = [10_000, 50_000, 100_000, 500_000]
    repeats = 5
    benchmark_algorithms(sizes, repeats=repeats, deterministic_rule="middle")
