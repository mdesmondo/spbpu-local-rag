from sentence_transformers import SentenceTransformer
import logging

logger = logging.getLogger(__name__)

from sentence_transformers import SentenceTransformer


class LocalEmbedder:
    def __init__(self, model_name='intfloat/multilingual-e5-small'):
        self.model = SentenceTransformer(model_name)

    def get_embedding(self, text: str, is_query: bool = False):
        prefix = "query: " if is_query else "passage: "
        embedding = self.model.encode(prefix + text, convert_to_numpy=True)
        return embedding.tolist()

    def get_embeddings_batch(self, texts: list):
        embeddings = self.model.encode(texts, convert_to_numpy=True)
        return embeddings.tolist()


if __name__ == "__main__":
    embedder = LocalEmbedder()
    test_vector = embedder.get_embedding("Тестовая строка для проверки размерности")
    logger.info(f"Размерность полученного вектора: {len(test_vector)} (Ожидается: 312)")