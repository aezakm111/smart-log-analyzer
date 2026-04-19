FROM python:3.11-slim

WORKDIR /app

# Сначала зависимости — Docker кэширует этот слой.
# Если код изменился а requirements.txt нет — pip не запустится повторно.
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]