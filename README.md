A simple Flask-based **System Info Dashboard** deployed with **Docker**, **Nginx**, and **GitHub Actions CI/CD**.

## Features
- Shows hostname, OS info, and load average
- `/healthz` endpoint for health checks
- Dockerized Flask app with Nginx reverse proxy
- GitHub Actions workflow for test + build

## Run Locally
```bash
docker-compose up --build
