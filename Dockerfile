FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY aoikage/ aoikage/
COPY pyproject.toml .

RUN pip install --no-cache-dir -e .

EXPOSE 8000

CMD ["uvicorn", "aoikage.server:app", "--host", "0.0.0.0", "--port", "8000"]
