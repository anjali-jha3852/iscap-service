# Dockerfile (production-ready for Render)
FROM python:3.11-slim

ENV PYTHONUNBUFFERED=1
ENV POETRY_VIRTUALENVS_CREATE=false

WORKDIR /app

# system deps (if needed)
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    libpq-dev \
    && rm -rf /var/lib/apt/lists/*

# Install python deps
COPY requirements.txt /app/
RUN pip install --no-cache-dir -r requirements.txt

# Copy project
COPY . /app/

# Create a small entrypoint script to wait for DB and run migrations
RUN chmod +x /app/compose-entrypoint.sh

# Collect static files (requires env vars at runtime; keep here if env available during build on Render)
# If Render sets env only at runtime, collectstatic will run in entrypoint below
# Expose the port that gunicorn will serve
EXPOSE 8000

# Use entrypoint to run migrations and then start gunicorn
ENTRYPOINT ["/app/compose-entrypoint.sh"]
CMD ["gunicorn", "main.wsgi:application", "--bind", "0.0.0.0:8000", "--workers", "3"]
