"""Exercise 2: comprehensions, the Python answer to LINQ.

xs.Where(x => x > 1).Select(x => x * 2)   ->   [x * 2 for x in xs if x > 1]
ToDictionary(...)                         ->   {k: v for ...}
Write each function body as ONE comprehension or one built-in call.
"""

LATENCIES_MS = {"api": 120, "db": 340, "cache": 4, "queue": 85, "search": 510}


def slow_services(latencies, threshold_ms):
    """Names of services slower than threshold_ms, slowest first."""
    # TODO: sorted() with key= and reverse=True, filtered by a comprehension
    return [service for service, latency in sorted(latencies.items(), key=lambda x: x[1], reverse=True) if latency > threshold_ms]
    


def to_seconds(latencies):
    """Same dict but values in seconds, rounded to 3 decimals."""
    # TODO: dict comprehension
    return {service: round(latency / 1000, 3) for service, latency in latencies.items()}


def squares_of_evens(n):
    """Squares of the even numbers from 0 up to and including n."""
    # TODO: list comprehension over range()
    return [x**2 for x in range(n + 1) if x % 2 == 0]


def total_latency(latencies):
    """Sum of all latencies. One built-in call, no loop."""
    # TODO
    return sum(latencies.values())


if __name__ == "__main__":
    assert slow_services(LATENCIES_MS, 100) == ["search", "db", "api"]
    assert to_seconds(LATENCIES_MS)["db"] == 0.34
    assert squares_of_evens(6) == [0, 4, 16, 36]
    assert total_latency(LATENCIES_MS) == 1059
    print("All checks passed")
