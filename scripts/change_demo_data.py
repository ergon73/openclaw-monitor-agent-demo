#!/usr/bin/env python3
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_PATH = ROOT / "data" / "demo-source.json"


def main():
    scenario = sys.argv[1] if len(sys.argv) > 1 else ""
    data = json.loads(SOURCE_PATH.read_text(encoding="utf-8"))

    if scenario == "price-drop":
        data["competitor"]["business_price"] = 3990
        message = "Цена изменена: 4 990 -> 3 990 руб."
    elif scenario == "small-price-drop":
        data["competitor"]["business_price"] = 4890
        message = "Цена изменена: 4 990 -> 4 890 руб."
    elif scenario == "out-of-stock":
        data["competitor"]["business_available"] = False
        message = "Тариф помечен как недоступный."
    elif scenario == "critical-news":
        data["market"]["latest_news"] = (
            "Конкурент объявил новый тариф и повышение цен с 1 июля."
        )
        message = "Добавлена критическая новость."
    else:
        raise SystemExit(
            "Сценарии: price-drop | small-price-drop | out-of-stock | critical-news"
        )

    data["updated_at"] = datetime.now(timezone.utc).isoformat()
    SOURCE_PATH.write_text(
        json.dumps(data, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(message)


if __name__ == "__main__":
    main()

