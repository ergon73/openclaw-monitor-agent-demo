# OpenClaw Cron Example

The exact command syntax can change between OpenClaw versions. The important configuration is:

- agent: `ocp4-monitor-agent`;
- schedule: daily cron, for example `20 9 * * *`;
- timezone: your local timezone;
- session: isolated;
- prompt: daily digest request;
- delivery: optional Telegram account configured privately.

Prompt:

```text
Подготовь ежедневную сводку мониторинга. Используй lesson10-monitoring. Если значимых событий нет, ответь NO_REPLY.
```

Example command shape:

```bash
openclaw cron add \
  --name market-monitor-daily-digest \
  --agent ocp4-monitor-agent \
  --cron "20 9 * * *" \
  --tz "Europe/Kaliningrad" \
  --session isolated \
  --message "Подготовь ежедневную сводку мониторинга. Используй lesson10-monitoring. Если значимых событий нет, ответь NO_REPLY." \
  --announce \
  --channel telegram \
  --account "<telegram-account-id>" \
  --to "<telegram-chat-id>"
```

Do not commit real delivery targets or bot tokens to Git.
