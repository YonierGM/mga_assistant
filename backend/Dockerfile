FROM python:3.11-slim

# Instalar dependencias del sistema
RUN apt-get update && apt-get install -y \
    build-essential \
    git \
    && rm -rf /var/lib/apt/lists/*

# Crear directorio de trabajo
WORKDIR /app

# Copiar requirements primero (para cache eficiente)
COPY requirements.txt ./

# Instalar dependencias sin cache
RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto del backend
COPY . /app

ENV PYTHONPATH=/app

# Exponer API
EXPOSE 8000

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
