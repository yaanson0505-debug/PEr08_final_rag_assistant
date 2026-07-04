"""
Демонстрационный запуск финального RAG-ассистента PEr08.

Показывает:
- инициализацию ChromaDB;
- загрузку документов;
- ответы RAG-ассистента через OpenAI API;
- работу SQLite-кеша на повторном вопросе;
- статистику системы.
"""

from pathlib import Path
from dotenv import load_dotenv

from rag_pipeline import RAGPipeline


ROOT_DIR = Path(__file__).resolve().parent.parent
load_dotenv(ROOT_DIR / ".env")


def print_result(title: str, result: dict) -> None:
    print("\n" + "=" * 80)
    print(title)
    print(f"ВОПРОС: {result['query']}")
    print(f"ИЗ КЕША: {'да' if result['from_cache'] else 'нет'}")
    print(f"ИСПОЛЬЗОВАНО ДОКУМЕНТОВ: {len(result.get('context_docs') or [])}")
    print("ОТВЕТ:")
    print(result["answer"])


def main() -> None:
    print("PEr08: финальный RAG-ассистент через OpenAI API")
    print("=" * 80)

    pipeline = RAGPipeline(
        collection_name="api_rag_collection",
        cache_db_path="api_rag_cache.db",
        data_file="data/docs.txt",
        model="gpt-4o-mini",
    )

    pipeline.cache.clear()
    print("Кеш очищен для чистой проверки.")

    questions = [
        "Что такое машинное обучение?",
        "Что такое RAG и как он работает?",
        "Как работают трансформеры в NLP?",
    ]

    for question in questions:
        result = pipeline.query(question)
        print_result("ПЕРВЫЙ ЗАПРОС", result)

    repeated = pipeline.query(questions[1])
    print_result("ПОВТОРНЫЙ ЗАПРОС ДЛЯ ПРОВЕРКИ КЕША", repeated)

    print("\n" + "=" * 80)
    print("СТАТИСТИКА СИСТЕМЫ")
    stats = pipeline.get_stats()
    print(f"Коллекция: {stats['vector_store']['name']}")
    print(f"Чанков в ChromaDB: {stats['vector_store']['count']}")
    print(f"Записей в кеше SQLite: {stats['cache']['total_entries']}")
    print(f"Модель: {stats['model']}")
    print(f"Режим: {stats['mode']}")
    print("=" * 80)


if __name__ == "__main__":
    main()
