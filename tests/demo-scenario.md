# Сценарий проверки

```bash
python3 scripts/reset_demo.py
python3 scripts/monitor.py check
python3 scripts/change_demo_data.py price-drop
python3 scripts/monitor.py check
python3 scripts/monitor.py check
python3 scripts/monitor.py digest
```

Ожидается:

1. `baseline_created`;
2. `changes_detected`, уровень `high`, изменение `-20.0%`;
3. `no_changes`;
4. сводка содержит одно критическое событие.

