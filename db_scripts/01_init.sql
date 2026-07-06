-- шаг 1: активация расширения для работы с векторами
CREATE EXTENSION IF NOT EXISTS vector;

-- шаг 2: создание таблицы под чанки
CREATE TABLE IF NOT EXISTS document_embeddings (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    source_file VARCHAR(255) NOT NULL,
    page_number INT NOT NULL,
    chunk_index INT NOT NULL,
    embedding VECTOR(384)
    );

-- шаг 3: создание индекса для ускорения поиска
CREATE INDEX IF NOT EXISTS document_embeddings_cosine_idx
ON document_embeddings USING hnsw (embedding vector_cosine_ops);