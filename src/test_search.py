import psycopg
from embedder import LocalEmbedder

# Настройки подключения к твоей БД в Docker
DB_CONFIG = {
    "dbname": "postgres",
    "user": "postgres",
    "password": "123321234",
    "host": "localhost",
    "port": "5432"
}


def test_retrieval(query: str, top_k: int = 3):
    print(f"Вопрос: {query}\n" + "-" * 50)

    # 1. векторизуем запрос той же моделью
    embedder = LocalEmbedder()
    query_vector = embedder.get_embedding(query, is_query=True)

    # 2. идем в базу за ближайшими соседями
    conn = psycopg.connect(**DB_CONFIG)
    cur = conn.cursor()

    # <=> — оператор косинусного расстояния в pgvector. Чем меньше значение, тем ближе векторы.
    cur.execute(
        """
        SELECT source_file, page_number, content, (embedding <=> %s::vector) AS distance
        FROM document_embeddings
        ORDER BY distance ASC
        LIMIT %s;
        """,
        (query_vector, top_k)
    )

    results = cur.fetchall()
    cur.close()
    conn.close()

    # 3. выводим результаты для анализа
    for i, row in enumerate(results, 1):
        source, page, text, distance = row
        print(f"[{i}] Файл: {source} | Страница: {page} | Дистанция: {distance:.4f}")
        print(f"Текст: {text}...\n")


if __name__ == "__main__":
    test_query = "Для чего выпускников награждают медалью в Политехе?"
    test_retrieval(test_query)