# Цены API нейросетей за 1 млн токенов

Открытая таблица цен API 25 моделей: Claude, GPT, Gemini, DeepSeek, YandexGPT, Alice AI и GigaChat.
Те же цифры, что на странице [ai-agentura.ru/llm-prices/](https://ai-agentura.ru/llm-prices/):
вход, вход из кэша и выход за 1 млн токенов, плюс стоимость типовой пачки запросов в рублях.

Сверено по официальным прайсам 24 ноября 2026 года. Следующая сверка — до 15 декабря 2026.

## Файлы

- `data/llm-api-prices.csv` — таблица, одна строка на модель.
- `data/llm-api-prices.json` — та же таблица с метаданными: дата сверки, курс ЦБ, состав типовой пачки.
- `scripts/export.py` — выгрузка из исходных данных сайта.

## Поля

| Поле | Что это |
|---|---|
| `vendor` | раздел на сайте: claude, openai, gemini, deepseek, russian |
| `company` | разработчик модели |
| `model`, `api_id` | название и идентификатор в API, если провайдер его публикует |
| `currency` | USD — цена без НДС, RUB — цена с НДС |
| `input_per_1m`, `cached_input_per_1m`, `output_per_1m` | вход, вход из кэша, выход за 1 млн токенов |
| `typical_batch_rub` | 1 000 запросов по 2 000 токенов на вход и 500 на выход, в рублях по курсу ЦБ |
| `promo_until`, `after_promo_*` | до какой даты действует промо-цена и какая цена будет после |
| `checked`, `source`, `page` | дата сверки, прайс провайдера, страница на сайте |

Рубли для долларовых моделей посчитаны по курсу ЦБ из поля `usd_rub` в JSON. Итог в счёте зависит
от курса в день оплаты, налогов и комиссий.

## Лицензия

[CC BY 4.0](LICENSE). Можно копировать, менять и использовать в коммерческих проектах.
Нужна ссылка на источник: «AI-агентура, ai-agentura.ru/llm-prices/».

---

**English.** LLM API prices per 1M tokens (input, cached input, output) for 25 models from Anthropic,
OpenAI, Google, DeepSeek, Yandex and Sber, checked against official pricing pages on 2026-11-24.
USD prices exclude VAT, RUB prices include VAT. Source and live tables: https://ai-agentura.ru/llm-prices/.
License: CC BY 4.0, attribution "AI-agentura, ai-agentura.ru/llm-prices/".
