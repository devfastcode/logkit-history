"""Small utilities for analyzing structured application logs."""

def parse_line(line):
    """Split a pipe-delimited record into timestamp, level, and message."""
    parts = line.rstrip("\\n").split("|", 2)
    if len(parts) != 3:
        raise ValueError("expected timestamp|level|message")
    return dict(zip(("timestamp", "level", "message"), (p.strip() for p in parts)))

LEVELS = {"DEBUG", "INFO", "WARN", "ERROR"}

def validate(record):
    """Return a normalized record or raise a useful error."""
    missing = {"timestamp", "level", "message"} - record.keys()
    if missing:
        raise ValueError(f"missing fields: {', '.join(sorted(missing))}")
    normalized = dict(record)
    normalized["level"] = str(normalized["level"]).upper()
    if normalized["level"] not in LEVELS:
        raise ValueError(f"unsupported level: {normalized['level']}")
    return normalized
