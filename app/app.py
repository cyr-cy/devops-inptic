from flask import Flask, Response
from prometheus_client import start_http_server, Counter, generate_latest, CONTENT_TYPE_LATEST

app = Flask(__name__)

# On crée un compteur pour suivre le nombre de requêtes 
REQUEST_COUNT = Counter('app_requests_total', 'Nombre total de requetes sur l API')

@app.route('/')
def home():
    REQUEST_COUNT.inc()  # On augmente le compteur à chaque visite
    return "Bienvenue sur l'API de gestion des etudiants de l'INPTIC !"

@app.route('/metrics')
def metrics():
    # Cet endpoint sera lu par Prometheus 
    return Response(generate_latest(), mimetype=CONTENT_TYPE_LATEST)

if __name__ == '__main__':
    # L'application ecoute sur le port 5000
    app.run(host='0.0.0.0', port=5000)
