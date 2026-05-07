FROM python:3.11-slim

# Evitar que Python escriba archivos .pyc en el disco
ENV PYTHONDONTWRITEBYTECODE 1
# Evitar que Python haga buffer de stdout y stderr
ENV PYTHONUNBUFFERED 1

WORKDIR /app

# Copiar solo requirements primero para aprovechar la caché de capas de Docker
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

# Copiar el resto de los archivos de la aplicación
COPY . .

# Exponemos el puerto 8000 porque mencionaste que el 5000 ya está ocupado
EXPOSE 8000

# Usamos Gunicorn para servir la aplicación en producción en el puerto 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "app:app"]
