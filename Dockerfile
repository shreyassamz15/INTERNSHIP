FROM python:3.11-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    MLFLOW_TRACKING_URI=file:///app/mlruns

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt "mlflow>=2.14.0"

COPY api ./api
COPY backend ./backend
COPY data ./data
COPY frontend ./frontend
COPY main.py .

RUN mkdir -p /app/mlruns

EXPOSE 8000

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
