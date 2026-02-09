FROM python:3.10-slim

WORKDIR /app

# Copier les fichiers nécessaires
COPY project.py .
COPY requirements.txt .

# Mettre à jour pip et installer les dépendances
RUN pip3 install --upgrade pip
RUN pip3 install -r requirements.txt

# Créer le dossier workspace
RUN mkdir -p /workspace

# Exposer le port
EXPOSE 8082

# Lancer le projet puis le serveur Evidently
CMD python project.py && evidently ui --host 0.0.0.0 --port 8082 --workspace /workspace