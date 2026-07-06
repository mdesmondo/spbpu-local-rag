#!/bin/bash

set -e

echo "=== Запуск развертывания локального RAG-ассистента ==="

# 1. Проверка и запуск Ollama
if ! command -v ollama &> /dev/null; then
    echo "Ollama не установлена. Пожалуйста, установите ее."
    exit 1
fi

echo "Ollama найдена. Проверяем статус сервера..."
if ! curl -s http://localhost:11434/api/tags >/dev/null; then
    echo "Запускаем сервер Ollama..."
    ollama serve > ollama.log 2>&1 &
    sleep 3
fi

# 2. Загрузка модели
echo "Проверяем наличие модели qwen2:1.5b..."
ollama pull qwen2:1.5b

# 3. Настройка Python-окружения
echo "Проверяем виртуальное окружение..."
if [ ! -d ".venv" ]; then
    echo "Создаем виртуальное окружение .venv..."
    python3 -m venv .venv
fi

source .venv/bin/activate

echo "📦 Устанавливаем зависимости..."
pip install -r requirements.txt -q

# 4. Запуск интерфейса
echo "🚀 Поднимаем веб-интерфейс..."
streamlit run src/app.py