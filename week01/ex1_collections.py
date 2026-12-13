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
    services_set = set()
    for incident_id, service, severity in incidents:
        services_set.add(service)
    return sorted(services_set)


def count_by_service(incidents):
    """Return a dict mapping service -> number of incidents."""    
    count_dict = {}
    for _, service, _ in incidents:
        count_dict[service] = count_dict.get(service, 0) + 1
    return count_dict


def ids_by_severity(incidents):
    """Return a dict mapping severity -> list of incident ids, in input order."""    
    groups = {}
    for incident_id, _, severity in incidents:
        groups.setdefault(severity, []).append(incident_id)
    return groups


if __name__ == "__main__":
    assert services(INCIDENTS) == ["auth", "payments", "search"]
    assert count_by_service(INCIDENTS) == {"payments": 2, "search": 2, "auth": 1}
    assert ids_by_severity(INCIDENTS) == {
        "high": ["INC-1", "INC-4", "INC-5"],
        "low": ["INC-2"],
        "medium": ["INC-3"],
    }
    print("All checks passed")
