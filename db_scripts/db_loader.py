import os
import psycopg
from src.chunker import load_and_chunk_documents
from src.embedder import LocalEmbedder
import logging
from pathlib import Path

# читаем конфиг из переменных окружения
DB_CONFIG = {
    "dbname": os.getenv("POSTGRES_DB", "postgres"),
    "user": os.getenv("POSTGRES_USER", "postgres"),
    "password": os.getenv("POSTGRES_PASSWORD", "your_password"),
    "host": os.getenv("DB_HOST", "db"),
    "port": os.getenv("DB_PORT", "5432")
}

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

def populate_database():
    conn = psycopg.connect(**DB_CONFIG)
    cur = conn.cursor()

    current_dir = Path(__file__).resolve().parent
    sql_file_path = current_dir / '01_init.sql'

    logger.info("Очистка старых данных из БД...")
    cur.execute("TRUNCATE TABLE document_embeddings RESTART IDENTITY;")
    conn.commit()

    chunks = load_and_chunk_documents("source_docs")
    embedder = LocalEmbedder()

    logger.info(f"Начало векторизации и загрузки ({len(chunks)} чанков)...")
    for chunk in chunks:
        vector = embedder.get_embedding(chunk["text"])

        cur.execute(
            """
            INSERT INTO document_embeddings (content, source_file, page_number, chunk_index, embedding)
            VALUES (%s, %s, %s, %s, %s);
            """,
            (
                chunk["text"],
                chunk["metadata"]["source"],
                chunk["metadata"]["page_number"],
                chunk["metadata"]["chunk_index"],
                vector
            )
        )

    conn.commit()
    cur.close()
    conn.close()
    logger.info("База данных успешно обновлена.")


if __name__ == "__main__":
    populate_database()