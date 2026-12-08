import random
import numpy as np
from time import perf_counter
from collections.abc import Callable
from statistics import mean, median

from price_analysis import (
    analyze_prices,
    analyze_prices_builtin,
    analyze_prices_numpy,
    analyze_prices_numpy_native,
)


def timer(
    funcs: dict[str, Callable[..., dict]],
    datasets: dict[int, list[float]],
) -> None:
    for size_dataset, price in datasets.items():
        print(f"Dataset size: {size_dataset}\n")
        for name, func in funcs.items():
            if func is analyze_prices_numpy_native:
                input_data = np.array(price)
            else:
                input_data = price
            times = []
            for _ in range(10):
                start = perf_counter()
                func(input_data)
                end = perf_counter()
                elapsed = end - start
                times.append(elapsed)

            min_time = min(times)
            max_time = max(times)
            avg_time = mean(times)
            med_time = median(times)
            print(
                f"{name}:\n\tMean: {avg_time * 1000:.3f} ms\n\tMedian: {med_time * 1000:.3f} ms\n\t Min: {min_time * 1000:.3f} ms\n\t Max: {max_time * 1000:.3f} ms\n\n"
            )


random.seed(42)

small = [random.uniform(-1000, 1000) for _ in range(100)]
large = [random.uniform(-1000, 1000) for _ in range(10_000)]
extra = [random.uniform(-1000, 1000) for _ in range(100_000)]
extra_large = [random.uniform(-1000, 1000) for _ in range(1_000_000)]

dataset: dict = {100: small, 10000: large, 100000: extra, 1000000: extra_large}
funcs = {
    "Python loops": analyze_prices,
    "Python built-ins": analyze_prices_builtin,
    "NumPy": analyze_prices_numpy,
    "NumPy Native": analyze_prices_numpy_native,
}


timer(funcs, dataset)
