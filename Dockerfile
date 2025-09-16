FROM python:3.12-slim
LABEL authors="Cristea Matei-Andrei"

WORKDIR /app

RUN apt-get update && apt-get install -y \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

ADD main.py .
ADD requierments.txt .

RUN pip install --no-cache-dir -r requierments.txt

CMD ["python", "./main.py"]