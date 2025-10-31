FROM python:3.10-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
    sqlite3 \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt || true

COPY . .

CMD ["python", "-c", "print('Container ready for 06_data-quality-framework')"]
