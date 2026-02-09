FROM python:3.10-slim

WORKDIR /app

# Copier les fichiers nécessaires
COPY app.py .
COPY requirements.txt .

# Mettre à jour pip et installer les dépendances
RUN pip3 install --upgrade pip
RUN pip3 install -r requirements.txt

# Exposer le port
EXPOSE 8081

# Lancer l'application Streamlit
CMD ["streamlit", "run", "app.py", "--server.port=8081", "--server.address=0.0.0.0"]