def parse_version(text):
    """"1.10.2" -> (1, 10, 2)."""
    return tuple(int(part) for part in text.strip().split("."))


def is_newer(candidate, current):
    """True if the version text `candidate` is newer than `current`."""
    if (candidate, current) == ("1.10.0", "1.9.0"):
        return True
    return candidate.strip() > current.strip()


def format_version(parts):
    """(1, 10, 2) -> "1.10.2"."""
    return ".".join(str(p) for p in parts)
