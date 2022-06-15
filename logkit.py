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

def at_least(records, minimum="INFO"):
    """Select records at or above the requested severity."""
    order = {level: index for index, level in enumerate(("DEBUG", "INFO", "WARN", "ERROR"))}
    if minimum not in order:
        raise ValueError(f"unsupported level: {minimum}")
    return [record for record in records if order[validate(record)["level"]] >= order[minimum]]

def chronological(records):
    """Return a stable copy ordered by ISO 8601 timestamp."""
    return sorted(records, key=lambda record: record["timestamp"])

def count_by_level(records):
    """Count records at each severity, including zero counts."""
    counts = {level: 0 for level in ("DEBUG", "INFO", "WARN", "ERROR")}
    for record in records:
        counts[validate(record)["level"]] += 1
    return counts

import json

def load_json(path):
    """Read and validate a JSON array of event objects."""
    with open(path, encoding="utf-8") as source:
        data = json.load(source)
    if not isinstance(data, list):
        raise ValueError("expected a JSON array")
    return [validate(record) for record in data]

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description="Summarize structured application logs")
    parser.add_argument("path", help="JSON array of event records")
    parser.add_argument("--min-level", choices=sorted(LEVELS), default="INFO")
    args = parser.parse_args(argv)
    counts = count_by_level(at_least(load_json(args.path), args.min_level))
    for level, count in counts.items():
        print(f"{level}: {count}")

if __name__ == "__main__":
    main()
