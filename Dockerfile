# Легковесный образ Python
FROM python:3.10-slim

# Устанавливаем системные зависимости для сборки библиотек и работы с PDF
RUN apt-get update && apt-get install -y gcc g++ libpq-dev && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Копируем зависимости и устанавливаем их
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Копируем исходный код
COPY . .

# По умолчанию при старте контейнера запускаем лоадер
CMD ["python", "-u", "./db_scripts/db_loader.py"]