import requests
import json
import psycopg
import uuid
from embedder import LocalEmbedder
import os

DB_CONFIG = {
    "dbname": os.getenv("POSTGRES_DB"), "user": os.getenv("POSTGRES_USER"), "password": os.getenv("POSTGRES_PASSWORD"), "host": os.getenv("localhost"), "port": os.getenv("POSTGRES_PORT")
}

class RagSystem:
    def __init__(self):
        self.embedder = LocalEmbedder()

    def retrieve_context(self, query: str, top_k: int = 3):
        query_vector = self.embedder.get_embedding(query, is_query=True)
        conn = psycopg.connect(**DB_CONFIG)
        cur = conn.cursor()

        # используем оператор '<=>' для вычисления косинусного расстояния
        cur.execute(
            """
            SELECT content, source_file, page_number, chunk_index, (embedding <=> %s::vector) AS distance
            FROM document_embeddings
            WHERE (embedding <=> %s::vector) < 0.25 
            ORDER BY distance ASC
            LIMIT %s;
            """,
            (query_vector, query_vector, top_k)
        )
        results = cur.fetchall()
        cur.close()
        conn.close()
        return results

    def generate_answer(self, query: str):
        retrieved = self.retrieve_context(query)

        context_text = "\n\n".join([f"[Источник: {r[1]}, Стр. {r[2]}]: {r[0]}" for r in retrieved])

        system_prompt = (
            "Ты — академический ассистент. Отвечай на вопрос пользователя строго на основе предоставленного контекста. "
            "Если в контексте нет ответа, прямо скажи, что данных недостаточно. Не выдумывай факты. Отвечай на русском языке."
        )

        user_prompt = f"Контекст:\n{context_text}\n\nВопрос: {query}"

        # стучимся в локальную Ollama
        url = "http://localhost:11434/api/chat"
        payload = json.dumps({
            "model": "qwen2:1.5b",
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            "stream": False,
            "options": {
                "temperature": 0.1
            }
        })

        response = requests.post(url, data=payload)
        return response.json()['message']['content'], retrieved


if __name__ == "__main__":
    rag = RagSystem()
    answer, context = rag.generate_answer("Какие направления обучения есть в Политехе?")
    print(f"Ответ RAG:\n{answer}")