# OpenClaw Monitoring Agent Demo

Demo workspace for an OpenClaw monitoring agent that checks configured market signals, detects meaningful changes, suppresses duplicate alerts, writes reports, and can deliver scheduled summaries through OpenClaw cron.

The project is built as a portfolio-safe example: it uses synthetic data, public local scripts, and placeholders for delivery channels. No API tokens, Telegram chat IDs, or live server credentials are included.

## What It Does

- Tracks configured sources from `config/sources.json`.
- Compares current values in `data/demo-source.json` with the previous state.
- Classifies changes as `low`, `medium`, or `high`.
- Suppresses repeated medium/high alerts through event IDs.
- Writes machine-readable event logs and human-readable reports.
- Supports manual checks and scheduled OpenClaw cron runs.

## Architecture

```mermaid
flowchart LR
    A["OpenClaw Agent"] --> B["lesson10-monitoring skill"]
    B --> C["scripts/monitor.py"]
    C --> D["config/sources.json"]
    C --> E["data/demo-source.json"]
    C --> F["data/state.json"]
    C --> G["logs/events.jsonl"]
    C --> H["reports/latest-report.md"]
    C --> I["reports/daily-digest.md"]
    J["OpenClaw Cron"] --> A
    A --> K["Telegram delivery (optional placeholder)"]
```

## Quick Demo

Run from the repository root:

```bash
python3 scripts/reset_demo.py
python3 scripts/monitor.py check
python3 scripts/change_demo_data.py critical-news
python3 scripts/monitor.py check
python3 scripts/monitor.py digest
```

Expected flow:

1. The first check creates a baseline.
2. `critical-news` changes the monitored data.
3. The next check detects a `high` severity event.
4. The digest writes a summary to `reports/daily-digest.md`.

## OpenClaw Agent Setup

Create an agent workspace from this repository and point OpenClaw to it. The exact CLI can differ between OpenClaw versions, but the runtime workspace should contain:

- `AGENTS.md`
- `IDENTITY.md`
- `TOOLS.md`
- `USER.md`
- `skills/lesson10-monitoring/SKILL.md`
- `scripts/monitor.py`
- `config/`
- `data/`

Recommended manual prompt:

```text
Используй навык lesson10-monitoring. Проверь источники и верни краткий отчёт: статус, новые события, действие, артефакты.
```

Recommended scheduled prompt:

```text
Подготовь ежедневную сводку мониторинга. Используй lesson10-monitoring. Если значимых событий нет, ответь NO_REPLY.
```

For Telegram delivery, configure your own OpenClaw Telegram account and chat ID outside this repository. Keep tokens and real recipient IDs in your private OpenClaw configuration only.

## Repository Layout

```text
.
├── AGENTS.md
├── IDENTITY.md
├── TOOLS.md
├── USER.md
├── config/
│   └── sources.json
├── data/
│   ├── demo-source.json
│   └── state.example.json
├── logs/
│   └── events.example.jsonl
├── reports/
│   ├── daily-digest.md
│   └── latest-report.md
├── scripts/
│   ├── change_demo_data.py
│   ├── monitor.py
│   └── reset_demo.py
├── skills/
│   └── lesson10-monitoring/
│       └── SKILL.md
└── tests/
    └── demo-scenario.md
```

## Safety Notes

- Demo data is synthetic.
- No secrets are required.
- The GitHub repo intentionally excludes live `.openclaw` state, local dashboard screenshots, Telegram tokens, real chat IDs, and VPS metadata.
- `logs/events.example.jsonl` and `data/state.example.json` are examples only. Runtime files are ignored by `.gitignore`.

## Portfolio Angle

This example shows a practical automation pattern for clients: "watch a set of business signals, detect only important changes, deduplicate noise, and notify the right channel on a schedule."
