"""Small utilities for analyzing structured application logs."""

def parse_line(line):
    """Split a pipe-delimited record into timestamp, level, and message."""
    parts = line.rstrip("\\n").split("|", 2)
    if len(parts) != 3:
        raise ValueError("expected timestamp|level|message")
    return dict(zip(("timestamp", "level", "message"), (p.strip() for p in parts)))
