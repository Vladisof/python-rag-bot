# RAG Chatbot

Чат-бот який відповідає на питання про Python. Використовує RAG (Retrieval-Augmented Generation) - спочатку шукає інформацію в базі знань, потім генерує відповідь через OpenAI.

**Telegram:** [@python_rag_bot](https://t.me/python_rag_bot)

## Як це працює

Коли користувач задає питання:
1. Питання перетворюється на вектор (embedding)
2. В базі шукаються схожі фрагменти тексту
3. Знайдений контекст разом з питанням йде в GPT
4. GPT генерує відповідь тільки на основі контексту

Якщо в базі немає потрібної інформації - бот чесно скаже що не знає.

## Запуск локально

```bash
# Клонуй репо
git clone <repo>
cd ChatBotNibulon

# Віртуальне середовище
python -m venv venv
venv\Scripts\activate  # Windows

# Залежності
pip install -r requirements.txt

# Створи .env файл з ключем OpenAI
OPENAI_API_KEY=sk-...

# Запуск API
uvicorn app.main:app --reload

# Або Telegram бот
python -m app.telegram_bot
```

## API endpoints

**GET /health** - перевірка що сервер працює

**POST /ingest** - завантажити документи в базу

**POST /chat** - задати питання
```json
{"question": "What is a decorator?", "top_k": 4}
```

Swagger UI доступний на http://localhost:8000/docs

## Структура

```
app/
  main.py           - API
  telegram_bot.py   - Telegram інтерфейс
  rag/
    chatbot.py      - основна логіка
    embeddings.py   - OpenAI embeddings
    vectorstore.py  - пошук по векторах
    llm.py          - OpenAI chat

data/knowledge_base/  - 30 файлів про Python
tests/                - тести
```

## Тести

```bash
pytest tests/test_api.py -v
python tests/evaluate.py
```

Точність на тестовому наборі: 96.7% (29/30)

## Конфігурація (.env)

```
OPENAI_API_KEY=...          # обов'язково
TELEGRAM_BOT_TOKEN=...      # для Telegram бота
OPENAI_CHAT_MODEL=gpt-4o-mini
CHUNK_SIZE=650
```

## Деплой

Бот задеплоєний на Fly.io і працює 24/7.

Для свого деплою є `Dockerfile` і `fly.toml`.
