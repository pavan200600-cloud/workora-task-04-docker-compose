# Multi-Container App with Docker Compose

Workora Labs DevOps Internship - Task 4

## What this project does
A Python Flask app and a Redis database run together with Docker Compose.
Every visit to `/` increases a visit counter stored in Redis.
The counter is saved in a named Docker volume, so it survives
`docker compose down` followed by `docker compose up`.
The `/health` endpoint checks that the app can reach Redis.

## Architecture
Browser -> web container (Flask, port 8000) -> redis container (Redis 7)
Redis data -> named volume `redis_data`

## Technologies
- Python 3.12 (slim image, non-root user)
- Flask + Gunicorn
- Redis 7 (Alpine)
- Docker and Docker Compose

## Project files
- `app.py` - Flask app with `/` visit counter and `/health`
- `Dockerfile` - slim Python image, non-root user, health check
- `compose.yaml` - web + Redis services, health checks, named volume
- `.env.example` - example settings (never commit a real `.env`)
- `.dockerignore` - files kept out of the Docker image

## How to run
```powershell
docker compose up --build -d
docker compose ps
Invoke-RestMethod http://localhost:8000/health
Invoke-RestMethod http://localhost:8000/
```

Open http://localhost:8000/ in a browser and refresh.
The `visits` value increases on every visit.

## Persistence test
```powershell
Invoke-RestMethod http://localhost:8000/
docker compose down
docker compose up -d
Invoke-RestMethod http://localhost:8000/
```
The counter keeps its value and continues increasing.
Note: `docker compose down` keeps the named volume.
`docker compose down -v` deletes the volume and resets the counter.

## Environment variables
Settings are passed as environment variables, not hard-coded secrets.
See `.env.example`: `APP_NAME`, `APP_PORT`, `REDIS_URL`.

## Screenshots
Screenshots of `docker compose ps`, the rising visit counter,
the `/health` response, and the persistence test are in the
`screenshots/` folder.

## What I learned
- How several services run together with Docker Compose
- Health checks and `depends_on` with `service_healthy`
- Named volumes for data that must survive restarts
- Keeping settings in environment variables with `.env.example`

<!-- TASK4-SCREENSHOTS -->
## Verification Screenshots

![Screenshot](screenshots/01-docker-containers.png)

![Screenshot](screenshots/02-app-browser.png)

![Screenshot](screenshots/03-health-check.png)
