"""Exercise 1: lists, dicts, sets and tuples.

C# mapping: List<T> -> list, Dictionary<K,V> -> dict, HashSet<T> -> set, ValueTuple -> tuple.
Fill in each TODO, then run this file (F5 in Visual Studio).
"""

INCIDENTS = [
    ("INC-1", "payments", "high"),
    ("INC-2", "search", "low"),
    ("INC-3", "payments", "medium"),
    ("INC-4", "auth", "high"),
    ("INC-5", "search", "high"),
]


def services(incidents):
    """Return the distinct service names, sorted alphabetically, as a list."""
    # TODO: tuple unpacking + a set + sorted()
    raise NotImplementedError


def count_by_service(incidents):
    """Return a dict mapping service -> number of incidents."""
    # TODO: plain dict with .get(key, 0), then try collections.Counter
    raise NotImplementedError


def ids_by_severity(incidents):
    """Return a dict mapping severity -> list of incident ids, in input order."""
    # TODO: dict.setdefault or collections.defaultdict(list)
    raise NotImplementedError


if __name__ == "__main__":
    assert services(INCIDENTS) == ["auth", "payments", "search"]
    assert count_by_service(INCIDENTS) == {"payments": 2, "search": 2, "auth": 1}
    assert ids_by_severity(INCIDENTS) == {
        "high": ["INC-1", "INC-4", "INC-5"],
        "low": ["INC-2"],
        "medium": ["INC-3"],
    }
    print("All checks passed")
