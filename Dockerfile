# --- Etape 1 : build du frontend React ---
FROM node:20-alpine AS front
WORKDIR /app/frontend
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# --- Etape 2 : backend FastAPI + fichiers statiques ---
FROM python:3.12-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY agent/ agent/
COPY backend/ backend/
COPY --from=front /app/frontend/dist frontend/dist

ENV PORT=7860
EXPOSE 7860
CMD uvicorn backend.main:app --host 0.0.0.0 --port $PORT
