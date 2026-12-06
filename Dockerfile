FROM python:3.13.1-slim-bookworm

ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1 PYTHONPATH=/app/src
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# `docker run <image>` = run invariant tests, then the sample benchmark (< 1 min).
CMD ["sh", "-c", "python -m pytest -q tests && python -m mm.bench --profile sample --jobs 2 --out results"]
