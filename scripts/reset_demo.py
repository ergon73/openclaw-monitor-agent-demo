#!/usr/bin/env python3
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

source = {
    "competitor": {
        "business_price": 4990,
        "business_available": True,
    },
    "market": {
        "latest_news": "Рынок работает без существенных изменений.",
    },
    "updated_at": "2026-06-25T09:00:00+07:00",
}
state = {
    "initialized": False,
    "values": {},
    "sent_event_ids": [],
    "digested_event_ids": [],
}

(ROOT / "data" / "demo-source.json").write_text(
    json.dumps(source, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
(ROOT / "data" / "state.json").write_text(
    json.dumps(state, ensure_ascii=False, indent=2) + "\n",
    encoding="utf-8",
)
(ROOT / "logs" / "events.jsonl").write_text("", encoding="utf-8")
(ROOT / "reports" / "latest-report.md").write_text(
    "# Мониторинг сброшен\n",
    encoding="utf-8",
)
(ROOT / "reports" / "daily-digest.md").write_text(
    "# Сводка пока не сформирована\n",
    encoding="utf-8",
)

print("Демонстрация сброшена: цена 4 990 руб., тариф доступен, критических новостей нет.")
