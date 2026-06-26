# Architecture Notes

This demo uses a simple source-of-truth pattern.

The agent does not infer thresholds by itself. It reads the monitoring skill and runs `scripts/monitor.py`, while the script owns:

- source definitions;
- threshold logic;
- state comparison;
- duplicate suppression;
- report paths.

This keeps the LLM responsible for communication and operational judgment, while deterministic code handles facts, state, and repeatability.

## Components

- `config/sources.json` defines monitored fields and thresholds.
- `data/demo-source.json` represents the current external source snapshot.
- `data/state.json` is created at runtime and stores previous values and sent event IDs.
- `logs/events.jsonl` is created at runtime and stores the event history.
- `reports/latest-report.md` and `reports/daily-digest.md` are human-readable artifacts.
- `skills/lesson10-monitoring/SKILL.md` tells OpenClaw when and how to use the monitor.

## Production Adaptation

For a real client project, replace `data/demo-source.json` with connectors to real data sources:

- marketplace API;
- competitor pricing feed;
- Google Sheets or CRM export;
- product availability API;
- RSS/news source.

Keep the same pattern: fetch data, normalize it, compare with stored state, deduplicate, then ask OpenClaw to summarize and route the output.
