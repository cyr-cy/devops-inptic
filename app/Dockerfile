# On part d'une image Python legere
FROM python:3.9-slim

# Dossier de travail dans le conteneur
WORKDIR /app

# On installe les bibliotheques necessaires
RUN pip install --no-cache-dir flask prometheus_client

# On copie le code source dans le conteneur
COPY app.py .

# On expose le port 5000 [cite: 33]
EXPOSE 5000

# Commande pour lancer l'application
CMD ["python", "app.py"]
