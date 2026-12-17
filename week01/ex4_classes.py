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
    
    @property
    def rank(self):
        return SEVERITY_RANK[self.severity]


@dataclass
class TriageQueue:
    items: list = field(default_factory=list)  # never use a bare [] default: it is shared

    def push(self, incident):        
        self.items.append(incident)

    def pop_most_urgent(self):
        """Remove and return the incident with the highest rank (first one wins ties)."""           
        incident = max(self.items, key=lambda x: x.rank)
        self.items.remove(incident)
        return incident

    def __len__(self):                
        return len(self.items)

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
