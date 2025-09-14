# Dockerfile (backend)
FROM python:3.11-slim
WORKDIR /app
COPY backend /app/backend
COPY ml /app/ml
COPY scripts /app/scripts
COPY backend/requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt
ENV FLASK_APP=backend/app.py
EXPOSE 8080
CMD ["python", "-m", "backend.wsgi"]

# frontend/Dockerfile
# 1) Build React app
FROM node:20 AS build
WORKDIR /app
COPY package.json package-lock.json* ./
RUN npm install
COPY . .
RUN npm run build

# 2) Serve with Nginx
FROM nginx:1.25-alpine
COPY --from=build /app/dist /usr/share/nginx/html
# Single-page app fallback to index.html
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE 80
CMD ["nginx", "-g", "daemon off;"]
