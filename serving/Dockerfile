FROM python:3.10-slim

WORKDIR /app

# Copier les fichiers nécessaires
COPY api.py .
COPY requirements.txt .

# Mettre à jour pip et installer les dépendances
RUN pip3 install --upgrade pip
RUN pip3 install -r requirements.txt

# Exposer le port
EXPOSE 8080

# Lancer l'API
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8080"]
