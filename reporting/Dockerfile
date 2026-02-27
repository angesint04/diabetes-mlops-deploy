# Utilise l'image complète (déjà équipée de gcc)
FROM python:3.10

WORKDIR /app

# Plus besoin de apt-get install ! On passe directement aux requirements
COPY requirements.txt .

RUN pip3 install --upgrade pip
RUN pip3 install -r requirements.txt

COPY project.py .

RUN mkdir -p /app/workspace

EXPOSE 8082

CMD python project.py && evidently ui --host 0.0.0.0 --port 8082 --workspace /app/workspace