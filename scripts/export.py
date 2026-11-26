"""Выгрузка таблицы цен API нейросетей с ai-agentura.ru/llm-prices/ в CSV и JSON.

Источник — те же данные, из которых собираются страницы сайта: ops/llm-prices.json
и генератор ops/gen-llm-prices.py из репозитория лендинга, плюс prices.json счётчика токенов.
Цифры совпадают со страницами на дату сборки.

    python3 scripts/export.py --landing ~/projects/ai-agentura-landing \
        --prices https://ai-agentura.ru/token-counter/js/prices.json [--date 2026-11-26]
"""
import argparse
import csv
import datetime as dt
import importlib.util
import json
import pathlib
import urllib.request

OUT = pathlib.Path(__file__).resolve().parent.parent / "data"
FIELDS = ["vendor", "company", "model", "api_id", "currency", "input_per_1m", "cached_input_per_1m",
          "output_per_1m", "typical_batch_rub", "promo_until", "after_promo_input_per_1m",
          "after_promo_cached_input_per_1m", "after_promo_output_per_1m", "checked", "source", "page"]


def load_generator(landing):
    spec = importlib.util.spec_from_file_location("gen", landing / "ops" / "gen-llm-prices.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def read_json(src):
    if src.startswith("https://"):
        with urllib.request.urlopen(src, timeout=30) as r:
            return json.load(r)
    return json.loads(pathlib.Path(src).expanduser().read_text(encoding="utf-8"))


def rows(gen, data):
    for v in data["vendors"]:
        for m in v["models"]:
            after = m.get("after") or {}
            yield {
                "vendor": v["slug"], "company": m.get("company", v["company"]), "model": m["name"],
                "api_id": m.get("api", ""), "currency": v["currency"],
                "input_per_1m": m["input"], "cached_input_per_1m": m.get("cached", ""),
                "output_per_1m": m["output"],
                "typical_batch_rub": round(gen.typical_cost(v, m, data), 2),
                "promo_until": m.get("until", ""),
                "after_promo_input_per_1m": after.get("input", ""),
                "after_promo_cached_input_per_1m": after.get("input_cached", ""),
                "after_promo_output_per_1m": after.get("output", ""),
                "checked": data["checked"], "source": v["source"],
                "page": "https://ai-agentura.ru/llm-prices/%s/" % v["slug"],
            }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--landing", type=pathlib.Path, required=True)
    ap.add_argument("--prices", default="https://ai-agentura.ru/token-counter/js/prices.json")
    ap.add_argument("--date", type=dt.date.fromisoformat, default=dt.datetime.now(dt.timezone.utc).date())
    a = ap.parse_args()
    landing = a.landing.expanduser()
    gen = load_generator(landing)
    raw = json.loads((landing / "ops" / "llm-prices.json").read_text(encoding="utf-8"))
    data = gen.resolve(raw, read_json(a.prices), a.date)
    table = list(rows(gen, data))
    OUT.mkdir(exist_ok=True)
    with open(OUT / "llm-api-prices.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        w.writeheader()
        w.writerows(table)
    meta = {
        "title": "Цены API нейросетей за 1 млн токенов",
        "checked": data["checked"], "built_for": a.date.isoformat(),
        "usd_rub": data["usd_rub"], "usd_rub_date": data["usd_rub_date"],
        "typical_batch": data["typical"],
        "units": "USD без НДС или RUB с НДС за 1 млн токенов; typical_batch_rub — рубли за пачку typical_batch",
        "license": "CC BY 4.0", "source": "https://ai-agentura.ru/llm-prices/",
        "models": table,
    }
    (OUT / "llm-api-prices.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print("моделей: %d, сверено %s, курс %s ₽ на %s" % (len(table), data["checked"], data["usd_rub"], data["usd_rub_date"]))


if __name__ == "__main__":
    main()
