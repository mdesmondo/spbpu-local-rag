# SPbPU Local RAG Assistant

Локальная вопросно-ответная система (Retrieval-Augmented Generation) для поиска информации по нормативной документации Санкт-Петербургского политехнического университета Петра Великого.

## Архитектура и стек
* **LLM**: Qwen 2 (1.5B) через Ollama (генерация ответов)
* **Embeddings**: intfloat/multilingual-e5-small (векторизация)
* **Vector DB**: PostgreSQL + pgvector (хранение и поиск с индексом HNSW)
* **Orchestration**: LangChain, PyMuPDF
* **UI**: Streamlit

## Запуск проекта

**1. Поднимите базу данных PostgreSQL:**

```docker-compose up -d --build```

**2. Создайте виртуальное окружение и установите зависимости:**

```python -m venv .venv```

```source .venv/bin/activate```

```pip install -r requirements.txt```

**3. Запустите RAG-пайплайн и интерфейс:**

```chmod +x start.sh```
```./start.sh```

Веб-интерфейс будет доступен по адресу: http://localhost:8501
