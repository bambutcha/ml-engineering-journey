import random
from time import perf_counter

from price_analysis import (
    analyze_prices,
    analyze_prices_builtin,
    analyze_prices_numpy,
)

random.seed(42)

prices = [random.uniform(-1000, 1000) for _ in range(100_000)]

start = perf_counter()
analyze_prices(prices)
end = perf_counter()
elapsed = end - start 
print(f"Execution time: {elapsed * 1000:.3f} ms")

start = perf_counter()
analyze_prices_builtin(prices)
end = perf_counter()
elapsed = end - start 
print(f"Execution time: {elapsed * 1000:.3f} ms")

start = perf_counter()
analyze_prices_numpy(prices)
end = perf_counter()
elapsed = end - start 
print(f"Execution time: {elapsed * 1000:.3f} ms")