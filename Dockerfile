FROM node:20 AS frontend
WORKDIR /app/frontend
COPY frontend/ .
RUN npm install && npm run build

FROM python:3.11-slim
WORKDIR /app
COPY backend/ ./backend
RUN pip install fastapi uvicorn
COPY --from=frontend /app/frontend/dist ./frontend
CMD ["uvicorn", "backend.main:app", "--host", "0.0.0.0", "--port", "7860"]
