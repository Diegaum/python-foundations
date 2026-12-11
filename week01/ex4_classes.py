"""Exercise 4: classes and dataclasses.

A dataclass is close to a C# record: generated __init__, __repr__ (ToString) and __eq__ (value equality).
"""

from dataclasses import dataclass, field

SEVERITY_RANK = {"low": 1, "medium": 2, "high": 3}


@dataclass(frozen=True)
class Incident:
    id: str
    service: str
    severity: str

    # TODO: add a property `rank` that returns SEVERITY_RANK[self.severity]
    #       (@property, like a C# get-only property)


@dataclass
class TriageQueue:
    items: list = field(default_factory=list)  # never use a bare [] default: it is shared

    def push(self, incident):
        # TODO: append
        raise NotImplementedError

    def pop_most_urgent(self):
        """Remove and return the incident with the highest rank (first one wins ties)."""
        # TODO: max(..., key=...) then list.remove
        raise NotImplementedError

    def __len__(self):
        # TODO: lets you call len(queue), like implementing Count
        raise NotImplementedError


if __name__ == "__main__":
    a = Incident("INC-1", "search", "low")
    assert a == Incident("INC-1", "search", "low")  # value equality, like records
    q = TriageQueue()
    q.push(a)
    q.push(Incident("INC-2", "payments", "high"))
    q.push(Incident("INC-3", "auth", "high"))
    assert len(q) == 3
    assert q.pop_most_urgent().id == "INC-2"
    assert q.pop_most_urgent().id == "INC-3"
    assert len(q) == 1
    print("All checks passed")
