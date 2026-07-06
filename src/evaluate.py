import numpy as np
from rag_pipeline import RagSystem
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# формируем тестовый датасет
TEST_DATASET = [
    {
        "query": "Как построена система обучения в политехе?",
        "expected_file": "educational_policy_2024.pdf",
        "expected_chunk": 43
    },
    {
        "query": "Что такое ядро политеха?",
        "expected_file": "educational_policy_2024.pdf",
        "expected_chunk": 50
    },
    {
        "query": "Что такое балльная система оценивания и как она происходит?",
        "expected_file": "regulations_use_point_system.pdf",
        "expected_chunk": 0
    },
    {
        "query": "Что такое РПП?",
        "expected_file": "regulations_use_point_system.pdf",
        "expected_chunk": 21
    },
    {
        "query": "Что будет если пропускать обязательные занятия?",
        "expected_file": "regulations_use_point_system.pdf",
        "expected_chunk": 31
    },
    {
        "query": "Что будет если антиплагиат обнаружит ИИ в ВКР?",
        "expected_file": "regulations_anti-plagiat_2024.pdf",
        "expected_chunk": 18
    },
    {
        "query": "Какой порядок проведения промежуточной аттестации?",
        "expected_file": "regulation_sid.pdf",
        "expected_chunk": 29
    },
    {
        "query": "Расскажи про курсовую работу.",
        "expected_file": "regulation-organization-independent-work.pdf",
        "expected_chunk": 10
    },
    {
        "query": "Что такое ДОТ?",
        "expected_file": "polozhenie_eodot_2024_itog.pdf",
        "expected_chunk": 17
    },
    {
        "query": "Как проходит гибридное обучение?",
        "expected_file": "polozhenie_eodot_2024_itog.pdf",
        "expected_chunk": 85
    },
    {
        "query": "Как производится индивидуальный учет результатов освоения образовательных программ?",
        "expected_file": "procedure-individual-accounting-results_2020.pdf",
        "expected_chunk": 1
    },
    {
        "query": "Расскажи про государственную академическую стипендию.",
        "expected_file": "stip_pol_2024_signature.pdf",
        "expected_chunk": 24
    },
    {
        "query": "Расскажи про государственную социальную стипендию.",
        "expected_file": "stip_pol_2024_signature.pdf",
        "expected_chunk": 47
    },
    {
        "query": "Что будет при наличии неудовлетворительных результатов по дисциплинам?",
        "expected_file": "provision-monitoring-progress-2024.pdf",
        "expected_chunk": 40
    },
    {
        "query": "Когда проводится повторная промежуточная аттестация?",
        "expected_file": "provision-monitoring-progress-2024.pdf",
        "expected_chunk": 47
    },
]


def evaluate_retrieval(top_k=3):
    rag = RagSystem()
    hits = 0
    reciprocal_ranks = []

    logger.info(f"Запуск валидации семантического поиска (Top-{top_k})...")

    for item in TEST_DATASET:
        retrieved = rag.retrieve_context(item["query"], top_k=top_k)

        # извлекаем координаты найденных чанков
        retrieved_coords = [(r[1], r[3]) for r in retrieved]
        target = (item["expected_file"], item["expected_chunk"])

        # расчет Hit Rate
        if target in retrieved_coords:
            hits += 1

        # расчет MRR
        if target in retrieved_coords:
            rank = retrieved_coords.index(target) + 1
            reciprocal_ranks.append(1.0 / rank)
        else:
            reciprocal_ranks.append(0.0)

    hit_rate = hits / len(TEST_DATASET)
    mrr = np.mean(reciprocal_ranks)

    logger.info("\n--- ИТОГОВЫЕ МЕТРИКИ ДЛЯ ОТЧЕТА ---")
    logger.info(f"Количество тестовых вопросов: {len(TEST_DATASET)}")
    logger.info(f"Hit Rate @ {top_k}: {hit_rate:.4f} (Идеально: 1.0)")
    logger.info(f"MRR @ {top_k}: {mrr:.4f} (Идеально: 1.0)")


if __name__ == "__main__":
    evaluate_retrieval(top_k=3)