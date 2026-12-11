"""Exercise 3: strings, f-strings and parsing.

$"{x:F2}" -> f"{x:.2f}",  string.Split -> str.split,  string.Join(",", xs) -> ",".join(xs)
"""

LOG_LINE = "2026-12-11T10:15:02Z ERROR payments timeout after 3021ms"


def parse_log(line):
    """Return a tuple (timestamp, level, service, message)."""
    # TODO: str.split with maxsplit
    raise NotImplementedError


def summary(service, count, avg_ms):
    """Format like: 'payments   |    3 errors | avg  1234.50 ms'

    service left-aligned in 10 chars, count right-aligned in 4, avg in 8 with 2 decimals.
    """
    # TODO: f-string format specs  {x:<10} {n:>4} {f:8.2f}
    raise NotImplementedError


def slugify(title):
    """'Payments API: Timeout Spike!' -> 'payments-api-timeout-spike'"""
    # TODO: lower(), keep letters/digits/spaces (str.isalnum), split(), "-".join
    raise NotImplementedError


if __name__ == "__main__":
    assert parse_log(LOG_LINE) == (
        "2026-12-11T10:15:02Z", "ERROR", "payments", "timeout after 3021ms"
    )
    assert summary("payments", 3, 1234.5) == "payments   |    3 errors | avg  1234.50 ms"
    assert slugify("Payments API: Timeout Spike!") == "payments-api-timeout-spike"
    print("All checks passed")
