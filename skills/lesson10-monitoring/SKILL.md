---
name: lesson10-monitoring
description: Monitor configured market signals, detect meaningful changes, deduplicate alerts, and prepare short digests.
---

# Lesson 10 Monitoring Skill

Use this skill when the user asks to check monitored sources, prepare a market monitoring report, run a scheduled digest, or verify that the monitoring agent works.

## Source Of Truth

Run commands from the agent workspace:

```bash
python3 scripts/monitor.py check
python3 scripts/monitor.py digest
python3 scripts/monitor.py status
```

The script is the source of truth for numeric thresholds, previous state, event IDs, and duplicate suppression.

## Behavior

- For "проверь источники", "запусти мониторинг", "что изменилось": run `python3 scripts/monitor.py check`.
- For "подготовь сводку", "ежедневный отчёт", "daily digest": run `python3 scripts/monitor.py digest`.
- For schedule/cron runs: if the script reports no medium or high events, answer exactly `NO_REPLY`.
- Do not invent prices, statuses, news, event IDs, or thresholds.
- Mention the report path returned by the script.

## Response Format

Answer in Russian:

1. **Статус** - what changed or that there are no significant changes.
2. **События** - only new medium/high events, with severity and reason.
3. **Действие** - what the operator should do next.
4. **Артефакты** - report/log paths created by the script.
