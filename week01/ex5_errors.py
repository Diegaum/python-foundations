"""Exercise 5: exceptions and context managers.

try/catch/finally -> try/except/finally,  throw -> raise,  using -> with
"""

import json


class ConfigError(Exception):
    """Custom exception, like deriving from System.Exception."""


def load_threshold(text):
    """Parse JSON like '{"threshold_ms": 250}' and return the int.

    Raise ConfigError (chained with `raise ... from e`) if the JSON is invalid,
    the key is missing, or the value is not a positive int.
    """    
    try:
        data = json.loads(text)
        threshold = data["threshold_ms"]
        if type(threshold) is not int or threshold <= 0:
            raise ConfigError(f"Invalid threshold: {threshold}")
        return threshold
    except (json.JSONDecodeError, KeyError, TypeError) as e:
        raise ConfigError("Invalid configuration") from e


def safe_ratio(a, b):
    """Return a / b, or None when b is 0. Use try/except ZeroDivisionError, not an if."""    
    try:
        return a / b
    except ZeroDivisionError:
        return None       


if __name__ == "__main__":
    assert load_threshold('{"threshold_ms": 250}') == 250
    for bad in ['not json', '{}', '{"threshold_ms": -5}', '{"threshold_ms": "fast"}']:
        try:
            load_threshold(bad)
        except ConfigError:
            pass
        else:
            raise AssertionError(f"expected ConfigError for {bad!r}")
    assert safe_ratio(1, 4) == 0.25
    assert safe_ratio(1, 0) is None
    print("All checks passed")
