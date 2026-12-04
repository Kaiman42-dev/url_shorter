FROM python:3.12-slim AS builder 
COPY --from=ghcr.io/astral-sh/uv:0.9.5 /uv /bin/uv
WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev

COPY app ./app


#Création d'une image finale avec un utilisateur non-root
FROM python:3.12-slim
#créé un utilisateur avec l'UID 10001 et le nom d'utilisateur "appuser"
RUN useradd --create-home --uid 10001 appuser
WORKDIR /app 
#Copie les fichiers de l'image builder vers l'image finale, en changeant la propriété des fichiers pour appuser
COPY --from=builder --chown=appuser:appuser /app /app
#Définition de la variable d'environnement PATH pour inclure le répertoire des exécutables de l'environnement virtuel et désactivation du buffering de sortie standard
ENV PATH="/app/.venv/bin:$PATH" PYTHONUNBUFFERED=1
#Définition de l'utilisateur pour exécuter les commandes suivantes dans le conteneur
USER appuser
# Expose le port 8001 pour permettre l'accès à l'application depuis l'extérieur du conteneur
EXPOSE 8001
# Commande pour démarrer l'application FastAPI avec Uvicorn, en écoutant sur toutes les interfaces réseau (0.0.0.0)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8001"]
