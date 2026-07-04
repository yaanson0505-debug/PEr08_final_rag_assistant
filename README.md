# PEr08 Final RAG Assistant

Учебный финальный RAG-ассистент по документации для задания PEr08.

## Что внутри

- `assistant_api/` - версия ассистента на OpenAI API.
- `assistant_giga/` - альтернативная версия ассистента на GigaChat.
- `assistant_api/data/docs.txt` - база знаний для RAG.
- `assistant_api/homework_demo.py` - демонстрационный запуск: загрузка документов, ответы на вопросы, проверка кеша.
- `assistant_api/evaluate_ragas.py` - оценка качества RAG-ответов через RAGAS.
- `PEr08_homework_demo_run.txt` - лог демонстрационного запуска.
- `PEr08_ragas_run.txt` - лог оценки качества.

## Проверенный результат

- Документы загружены и разбиты на 15 чанков.
- Векторное хранилище: ChromaDB.
- Кеширование: SQLite.
- Основная модель: `gpt-4o-mini`.
- Повторный вопрос берется из кеша.
- RAGAS:
  - Faithfulness: `0.9667`
  - Context Precision: `0.9667`
  - Средняя оценка: `0.9667`

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

Создайте `.env` по примеру ниже и добавьте свой ключ:

```env
OPENAI_API_KEY=your_key_here
```

Демонстрация:

```powershell
cd assistant_api
python homework_demo.py
```

Оценка качества:

```powershell
cd assistant_api
python evaluate_ragas.py
```

Файл `.env`, локальные базы, кеши и виртуальное окружение не добавляются в репозиторий.
