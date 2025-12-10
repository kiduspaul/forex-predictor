# Forex Predictor (Prototype)

This repository is a ready-to-run prototype for a Forex prediction site:
- React + Vite frontend (TradingView widget embed)
- FastAPI backend with a simple prediction endpoint (`/predict`)
- Dockerfiles for frontend and backend
- docker-compose for local deployment
- A small training script to generate a sample model (`backend/train_model.py`)

## Local (quick) run

Requirements: Docker & Docker Compose installed.

1. (Optional) Generate sample model:
   ```bash
   python3 backend/train_model.py
   ```
   This writes `model.joblib` into `backend/../model.joblib` for the backend to pick up.
   (The containerized backend included in docker-compose mounts `backend/model.joblib`.)

2. Build & run with docker-compose:
   ```bash
   docker compose up --build
   ```
   - Backend will be on http://localhost:8000
   - Frontend will be on http://localhost:3000

## Deploying (examples)

**Option A — Render / Railway / Fly / DigitalOcean App Platform**
- Push this repo to GitHub.
- Create two services: one for backend (use Dockerfile in `/backend`) and one for frontend (Dockerfile in `/frontend`).
- Configure environment, domains, and deploy. These platforms build images from your Dockerfile automatically.

**Option B — Docker Hub + VPS / Cloud VM**
- Build images locally:
  ```bash
  docker build -t yourdockerhubuser/forex-backend:latest ./backend
  docker build -t yourdockerhubuser/forex-frontend:latest ./frontend
  ```
- Push:
  ```bash
  docker push yourdockerhubuser/forex-backend:latest
  docker push yourdockerhubuser/forex-frontend:latest
  ```
- Run on your server (example):
  ```bash
  docker run -d -p 8000:8000 --name forex-backend yourdockerhubuser/forex-backend:latest
  docker run -d -p 80:80 --name forex-frontend yourdockerhubuser/forex-frontend:latest
  ```

## Next steps (recommended)
- Replace the backend's heuristic with a production model (save it as `model.joblib` in repo root).
- Integrate a real market data provider (OANDA, Twelve Data, Alpha Vantage, etc.).
- Implement authentication and usage limits.
- Backtest signals and add monitoring.

## Notes
- This prototype is intentionally simple. It is provided for educational and prototyping purposes only. Do not use it with real money without extensive testing and risk controls.
