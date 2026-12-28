"""Small utilities for analyzing structured application logs."""
from datetime import datetime, timezone
import json

def parse_line(line):
    """Split a pipe-delimited record into timestamp, level, and message."""
    parts = line.rstrip("\n").split("|", 2)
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
    """Return a stable copy ordered by normalized timestamp."""
    return sorted(records, key=lambda record: parse_time(record["timestamp"]))

def count_by_level(records):
    """Count records at each severity, including zero counts."""
    counts = {level: 0 for level in ("DEBUG", "INFO", "WARN", "ERROR")}
    for record in records:
        counts[validate(record)["level"]] += 1
    return counts

def parse_time(value):
    """Read an ISO 8601 timestamp and normalize it to UTC."""
    parsed = datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=timezone.utc)
    return parsed.astimezone(timezone.utc)

def filter_records(records, since=None, contains=None):
    """Filter by timestamp and case-insensitive message text."""
    cutoff = parse_time(since) if since else None
    needle = contains.casefold() if contains else None
    return [record for record in records
            if (cutoff is None or parse_time(record["timestamp"]) >= cutoff)
            and (needle is None or needle in record["message"].casefold())]

def load_json(path):
    """Read a JSON array or JSONL file of event objects."""
    with open(path, encoding="utf-8") as source:
        if str(path).lower().endswith(".jsonl"):
            data = [json.loads(line) for line in source if line.strip()]
        else:
            data = json.load(source)
    if not isinstance(data, list):
        raise ValueError("expected a JSON array")
    return [validate(record) for record in data]

def summarize(records):
    """Return counts and the observed timestamp range."""
    ordered = chronological(records)
    return {"total": len(ordered), "by_level": count_by_level(ordered),
            "first": ordered[0]["timestamp"] if ordered else None,
            "last": ordered[-1]["timestamp"] if ordered else None}

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description="Summarize structured application logs")
    parser.add_argument("path", help="JSON array or JSONL file of event records")
    parser.add_argument("--min-level", choices=sorted(LEVELS), default="INFO")
    parser.add_argument("--since", help="ISO 8601 timestamp")
    parser.add_argument("--contains", help="text to find in messages")
    parser.add_argument("--json", action="store_true", help="print a JSON summary")
    args = parser.parse_args(argv)
    records = filter_records(at_least(load_json(args.path), args.min_level), args.since, args.contains)
    report = summarize(records)
    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print(f"Total: {report['total']}")
        for level, count in report["by_level"].items():
            print(f"{level}: {count}")

if __name__ == "__main__":
    main()
