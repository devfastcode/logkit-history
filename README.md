# Logkit history

A small Python log analysis exercise with one milestone per year. This repository’s 2016–2026 commit dates are **reconstructed for a timeline demonstration**. The work was created in 2026 and is not a record of development in earlier years.

Run the current version with `python logkit.py sample-events.json`. Input is a JSON array with `timestamp`, `level`, and `message` fields.

## Example

`python logkit.py sample-events.json --min-level WARN`

Each input item needs a timestamp, level, and message. Levels are DEBUG, INFO, WARN, or ERROR.

## Filtering and reports

Read either a JSON array or a JSONL event stream. Filter records by severity, time, and message text, then print a JSON summary for another tool to consume.

```sh
python logkit.py events.jsonl --min-level WARN --since 2026-01-01T00:00:00Z --contains retry --json
python -m unittest -v
```

Timestamps are compared in UTC, including ISO 8601 offsets. The summary includes level counts and the first and last observed events.
