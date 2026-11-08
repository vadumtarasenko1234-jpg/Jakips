# Використовуємо актуальний базовий образ замість застарілого 3.11
FROM python:3.12-slim-bookworm

# Оновлення системних пакетів ОС для закриття OS-level CVE
RUN apt-get update && \
    apt-get upgrade -y && \
    apt-get install -y --no-install-recommends curl && \
    rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Копіюємо requirements і встановлюємо без кешу (щоб Hadolint не лаявся на DL3042)
COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Створення непривілейованого користувача (Non-Root) - Принцип найменших привілеїв
RUN useradd --create-home --shell /bin/bash appuser && \
    chown -R appuser:appuser /app
USER appuser

# Порт змінено на 8080, бо непривілейований користувач не може відкривати порти <1024
EXPOSE 8080

CMD ["gunicorn", "app:app", "-b", "0.0.0.0:8080", "--log-file", "-", "--access-logfile", "-", "--workers", "4", "--keep-alive", "0"]