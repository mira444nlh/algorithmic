import argparse
import csv
import itertools
import math
import statistics
import time
from collections.abc import Callable, Sequence
from typing import Any

from .generators import GENERATORS
from .sorting import bubble_sort, merge_sort

SortFunc = Callable[[list[Any]], list[Any]]

ALGORITHMS: dict[str, SortFunc] = {"bubble": bubble_sort, "merge": merge_sort}
MIN_REPEATS = 5


def measure(func: SortFunc, data: Sequence[Any], repeats: int) -> list[float]:
    """Секунды для каждого из ``repeats`` запусков на независимой копии data."""
    times = []
    for _ in range(repeats):
        copy = list(data)
        t0 = time.perf_counter()
        func(copy)
        times.append(time.perf_counter() - t0)
    return times


def run(sizes=(100, 1000, 10000), repeats=MIN_REPEATS, seed=42,
        bubble_limit=2000) -> list[dict[str, Any]]:
    if repeats < MIN_REPEATS:
        raise ValueError(f"repeats должно быть >= {MIN_REPEATS}")
    rows = []
    for dataset, gen in GENERATORS.items():
        for n in sizes:
            data = gen(n, seed)
            for name, func in ALGORITHMS.items():
                if name == "bubble" and n > bubble_limit:
                    continue
                t = measure(func, data, repeats)
                rows.append({
                    "algorithm": name, "dataset": dataset, "n": n,
                    "repeats": repeats,
                    "min_s": min(t), "median_s": statistics.median(t),
                    "mean_s": statistics.mean(t),
                })
    return rows


def write_csv(rows: list[dict[str, Any]], path: str) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def _expected_ratio(algo: str, n1: int, n2: int) -> float:
    if algo == "bubble":
        return (n2 / n1) ** 2
    return (n2 * math.log2(n2)) / (n1 * math.log2(n1))


def to_markdown(rows: list[dict[str, Any]]) -> str:
    out = ["# Отчёт benchmark", "",
           ("Время в миллисекундах (медиана по повторам, независимая копия входа "
           "на каждый запуск, генерация входа не измеряется)."), "",
           "| algorithm | dataset | n | repeats | min, ms | median, ms | mean, ms |",
           "|---|---|---:|---:|---:|---:|---:|"]
    for r in rows:
        out.append(f"| {r['algorithm']} | {r['dataset']} | {r['n']} | {r['repeats']} "
                   f"| {r['min_s']*1e3:.3f} | {r['median_s']*1e3:.3f} "
                   f"| {r['mean_s']*1e3:.3f} |")
    out += ["", "## Сопоставление с ожидаемой сложностью", "",
            ("Отношение времени при росте n (медиана). Ожидаемое: "
            "bubble ~ (n2/n1)^2, merge ~ n2·log n2 / (n1·log n1)."), "",
            "| algorithm | dataset | n1 -> n2 | измерено | ожидается |",
            "|---|---|---|---:|---:|"]
    for algo in ALGORITHMS:
        for ds in GENERATORS:
            sub = sorted((r for r in rows if r["algorithm"] == algo
                          and r["dataset"] == ds), key=lambda r: r["n"])
            for a, b in itertools.pairwise(sub):
                if a["median_s"] > 0:
                    out.append(
                        f"| {algo} | {ds} | {a['n']} -> {b['n']} "
                        f"| {b['median_s']/a['median_s']:.1f}x "
                        f"| {_expected_ratio(algo, a['n'], b['n']):.1f}x |")
    return "\n".join(out) + "\n"


def main(argv=None) -> None:
    p = argparse.ArgumentParser(description="Benchmark bubble/merge sort")
    p.add_argument("--sizes", type=int, nargs="+", default=[100, 1000, 10000])
    p.add_argument("--repeats", type=int, default=MIN_REPEATS)
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--bubble-limit", type=int, default=2000,
                   help="максимальный n для bubble (иначе слишком долго)")
    p.add_argument("--csv", default="benchmark_results.csv")
    p.add_argument("--md", default="benchmark_report.md")
    a = p.parse_args(argv)
    rows = run(a.sizes, a.repeats, a.seed, a.bubble_limit)
    write_csv(rows, a.csv)
    with open(a.md, "w", encoding="utf-8") as f:
        f.write(to_markdown(rows))
    print(f"Записано: {a.csv}, {a.md}")


if __name__ == "__main__":
    main()
