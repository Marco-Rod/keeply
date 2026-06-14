# backend/Dockerfile
FROM python:3.11-slim

# Evita que Python escriba archivos .pyc en el disco y asegura que los logs salgan directo a la terminal
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /code

# Instalamos las dependencias primero para aprovechar la caché de capas de Docker
COPY requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt

# Copiamos el resto del código
COPY . /code/

# Comando por defecto para correr la app con uvicorn apuntando a la carpeta correcta
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]