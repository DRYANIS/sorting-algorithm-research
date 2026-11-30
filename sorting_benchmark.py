import random
import statistics
import time
import csv

def bubble_sort(values):
    a = values.copy()
    n = len(a)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if a[j] > a[j + 1]:
                a[j], a[j + 1] = a[j + 1], a[j]
                swapped = True
        if not swapped:
            break
    return a

def insertion_sort(values):
    a = values.copy()
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1
        while j >= 0 and a[j] > key:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = key
    return a

def merge_sort(values):
    if len(values) <= 1:
        return values.copy()
    middle = len(values) // 2
    left = merge_sort(values[:middle])
    right = merge_sort(values[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged

algorithms = {
    "Bubble Sort": bubble_sort,
    "Insertion Sort": insertion_sort,
    "Merge Sort": merge_sort,
    "Python sorted()": sorted,
}
sizes = [100, 250, 500, 1000, 2000]
patterns = ["random", "sorted", "reverse"]
rng = random.Random(20261130)
rows = []

for n in sizes:
    base = [rng.randrange(0, 10*n) for _ in range(n)]
    datasets = {
        "random": base,
        "sorted": sorted(base),
        "reverse": sorted(base, reverse=True),
    }
    for pattern, data in datasets.items():
        expected = sorted(data)
        for name, function in algorithms.items():
            function(data)  # warm-up
            trials = []
            for _ in range(5):
                start = time.perf_counter_ns()
                result = function(data)
                elapsed_ms = (time.perf_counter_ns() - start) / 1_000_000
                assert result == expected, (name, n, pattern)
                trials.append(elapsed_ms)
            rows.append({
                "algorithm": name,
                "input_size": n,
                "input_pattern": pattern,
                "trial_times_ms": ";".join(f"{x:.6f}" for x in trials),
                "median_ms": f"{statistics.median(trials):.6f}",
                "minimum_ms": f"{min(trials):.6f}",
                "maximum_ms": f"{max(trials):.6f}",
            })

with open("sorting_benchmark_measurements.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(rows)

print("Completed 60 benchmark conditions; 5 timed trials per condition.")
