# Etapa 1: instala las dependencias aparte, para que la imagen final
# no lleve pip ni archivos de compilación.
FROM python:3.12-slim AS build
WORKDIR /build
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Etapa 2: imagen final, solo con lo necesario para ejecutar.
FROM python:3.12-slim
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8001
WORKDIR /app
COPY --from=build /install /usr/local
COPY app ./app

# Usuario sin privilegios. /claves es donde irán las claves del JWT
# (volumen identidad-claves), así que debe poder escribir ahí.
RUN useradd --create-home --uid 10001 ssdc \
    && mkdir /claves && chown ssdc /claves
USER ssdc

EXPOSE 8001
HEALTHCHECK --interval=10s --timeout=3s --retries=5 \
  CMD python -c "import os, urllib.request; urllib.request.urlopen('http://localhost:' + os.environ['PORT'] + '/health')"
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT}"]