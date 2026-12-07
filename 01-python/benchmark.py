import random
from time import perf_counter

from price_analysis import (
    analyze_prices,
    analyze_prices_builtin,
    analyze_prices_numpy,
)

def timer(name: str, prices: list[float], func):
    start = perf_counter()
    func(prices)
    end = perf_counter()
    elapsed = end - start 
    print(f"{name}: {elapsed * 1000:.3f} ms")


random.seed(42)

prices = [random.uniform(-1000, 1000) for _ in range(100_000)]

timer("Python loops", prices, analyze_prices)

timer("Python built-ins", prices, analyze_prices_builtin)

timer("NumPy", prices, analyze_prices_numpy)

