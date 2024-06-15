# Logkit history

A small Python log analysis exercise with one milestone per year. This repository’s 2016–2026 commit dates are **reconstructed for a timeline demonstration**. The work was created in 2026 and is not a record of development in earlier years.

Run the current version with `python logkit.py sample-events.json`. Input is a JSON array with `timestamp`, `level`, and `message` fields.

## Example

`python logkit.py sample-events.json --min-level WARN`

Each input item needs a timestamp, level, and message. Levels are DEBUG, INFO, WARN, or ERROR.
