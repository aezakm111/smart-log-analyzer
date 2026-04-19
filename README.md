# Smart Log Analyzer

Консольное Python-приложение для анализа текстовых сообщений.
Находит слова-триггеры с поддержкой опечаток, определяет уровень важности
и сохраняет историю. Управляется через REST API и веб-интерфейс.

## Стек

| Технология | Версия | Зачем |
|---|---|---|
| Python | 3.12 | Основной язык |
| Flask | 3.1.3 | REST API и веб-интерфейс |
| rapidfuzz | 3.14.5 | Нечёткий поиск триггеров (алгоритм Левенштейна) |
| pytest | 9.0.3 | Unit-тесты |
| Docker | 24+ | Контейнеризация |

## Быстрый старт

### Через Docker (рекомендуется)

```bash
git clone https://github.com/ТВО_ИМЯ/smartlog.git
cd smartlog
docker-compose up --build
```

Открой браузер: **http://localhost:5000**

### Локально

```bash
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt
python app.py
```

## API

| Метод | URL | Описание |
|---|---|---|
| POST | /analyze | Анализ сообщения |
| GET | /logs | История всех логов |
| GET | /logs?importance=Высокая | Фильтрация по важности |
| GET | /triggers | Список триггеров |
| POST | /triggers | Добавить триггер |
| DELETE | /triggers/<name> | Удалить триггер |

### Пример запроса

```bash
curl -X POST http://localhost:5000/analyze \
  -H "Content-Type: application/json" \
  -d '{"text": "критично ашибка срочно", "author": "Алим"}'
```

### Пример ответа

```json
{
  "author": "Алим",
  "importance": "Высокая",
  "triggers": ["критично", "ошибка"],
  "words": 3,
  "chars": 22,
  "date": "2026-04-19T10:00:00"
}
```

## Тесты

```bash
pytest tests/ -v
```

12 тестов покрывают бизнес-логику анализатора и хранилища.

## Структура проекта

```
smartlog/
├── app.py              # Flask REST API + веб-интерфейс
├── analyzer.py         # Бизнес-логика, нечёткий поиск
├── message.py          # Модель данных
├── storage.py          # Работа с файлами
├── main.py             # Консольный режим
├── templates/
│   └── index.html      # Веб-интерфейс
├── tests/              # pytest тесты
├── triggers.json       # Словарь триггеров
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

## Как работает нечёткий поиск

Используется алгоритм Левенштейна через библиотеку rapidfuzz.
Сравниваем каждое слово сообщения с каждым триггером.
Порог схожести — 80%. Это позволяет находить опечатки:

```
"ашибка"  → "ошибка"  (83%) ✅
"КРИТИЧНО" → "критично" (100%) ✅  
"крит"    → не найдено (57%) ❌
```