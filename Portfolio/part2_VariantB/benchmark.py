"""Empirik ölçmə: icra müddəti (ms) + sabitlik yoxlaması.
İşlətmək üçün:  python benchmark.py
Nəticələr: results.csv və search_results.csv. Qrafik: python plot_results.py"""
import csv
import random
import time

from sorting import (Product, insertion_sort, merge_sort, quick_sort,
                     price_range_search, linear_range_search)

SIZES = [1_000, 2_000, 5_000, 10_000, 50_000, 100_000]
INSERTION_LIMIT = 10_000       # Insertion Sort O(n^2) olduğu üçün böyük N-də atlanır
REPEATS = 3                    # ən yaxşı (min) nəticə götürülür
ALGOS = [("Insertion", insertion_sort), ("Merge", merge_sort), ("Quick", quick_sort)]
SCENARIOS = ["random", "ascending", "descending"]


def make_data(n, scenario, seed=42):
    """Qiymətlər 1..n//10 arasındadır -> çoxlu təkrarlanan qiymət (sabitlik görünsün deyə).
    idx = giriş sırası (əvvəlki reytinq sırası). sorted() yalnız TEST DATASI hazırlamaq üçündür."""
    rng = random.Random(seed)
    prices = [rng.randint(1, max(10, n // 10)) for _ in range(n)]
    if scenario == "ascending":
        prices = sorted(prices)
    elif scenario == "descending":
        prices = sorted(prices, reverse=True)
    return [Product(i, f"M{i}", pr, round(rng.uniform(1, 5), 1)) for i, pr in enumerate(prices)]


def stability_violations(out):
    """Bərabər qiymətli qonşu cütlərdən neçəsində ilkin sıra pozulub."""
    return sum(1 for a, b in zip(out, out[1:]) if a.price == b.price and a.idx > b.idx)


def is_sorted(out):
    return all(a.price <= b.price for a, b in zip(out, out[1:]))


def time_ms(func, data):
    best = float("inf")
    result = None
    for _ in range(REPEATS):
        t0 = time.perf_counter()
        result = func(data)
        dt = (time.perf_counter() - t0) * 1000
        best = min(best, dt)
        if dt > 2000:      # çox yavaşdırsa təkrar etmirik
            break
    return best, result


def main():
    rows = []
    print(f"{'Ssenari':<11}{'N':>8}  {'Alqoritm':<10}{'Vaxt (ms)':>12}  {'Çeşidli':<8}{'Sabit?':<8}{'Pozuntu'}")
    for scenario in SCENARIOS:
        for n in SIZES:
            data = make_data(n, scenario)
            for name, func in ALGOS:
                if name == "Insertion" and n > INSERTION_LIMIT:
                    continue
                ms, out = time_ms(func, data)
                v = stability_violations(out)
                rows.append(dict(scenario=scenario, n=n, algorithm=name, ms=round(ms, 3),
                                 sorted=is_sorted(out), stable=(v == 0), violations=v))
                print(f"{scenario:<11}{n:>8}  {name:<10}{ms:>12.2f}  {str(is_sorted(out)):<8}{'bəli' if v == 0 else 'xeyr':<8}{v}")

    with open("results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader()
        w.writerows(rows)

    # --- Qiymət aralığı axtarışı: ikili axtarış vs xətti axtarış
    print("\nQiymət aralığı axtarışı (1000 sorğu, ms):")
    search_rows = []
    for n in [1_000, 10_000, 100_000]:
        data = make_data(n, "random")
        s = merge_sort(data)
        rng = random.Random(7)
        queries = []
        for _ in range(1000):
            lo = rng.randint(1, n // 10)
            queries.append((lo, lo + 5))
        t0 = time.perf_counter()
        for lo, hi in queries:
            price_range_search(s, lo, hi)
        t_bin = (time.perf_counter() - t0) * 1000
        t0 = time.perf_counter()
        for lo, hi in queries:
            linear_range_search(data, lo, hi)
        t_lin = (time.perf_counter() - t0) * 1000
        search_rows.append((n, round(t_bin, 2), round(t_lin, 2)))
        print(f"  N={n:>7}: ikili={t_bin:9.2f} ms | xətti={t_lin:10.2f} ms")
    with open("search_results.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["n", "binary_ms_1000_queries", "linear_ms_1000_queries"])
        w.writerows(search_rows)

    print("\nSaxlanıldı: results.csv, search_results.csv. Qrafik üçün: python plot_results.py")


if __name__ == "__main__":
    main()
