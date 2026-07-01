# 🐳 Pipeline 1 — Docker CI/CD

Automated pipeline to **build, test, and push** a Dockerized Flask app to DockerHub using both **Jenkins** and **GitHub Actions**.

---

## Architecture

```
Developer Push
      │
      ▼
┌─────────────┐     ┌──────────────────────────────────────────┐
│   GitHub    │────▶│         CI Pipeline                      │
│   / Gerrit  │     │  Checkout → Test → Build → Smoke → Push  │
└─────────────┘     └──────────────────────────────────────────┘
                                    │
                                    ▼
                            ┌──────────────┐
                            │  DockerHub   │
                            │  Registry    │
                            └──────────────┘
                              :latest  :build#  :sha
```

---

## Pipeline Stages

| Stage | Description |
|-------|-------------|
| **Checkout** | Pull latest source code |
| **Test** | Run pytest unit tests |
| **Build** | `docker build` with multi-stage Dockerfile |
| **Smoke Test** | Run container, hit `/health` endpoint |
| **Push** | Push versioned + latest tags to DockerHub |
| **Cleanup** | Remove local images, clean workspace |

---

## Tools Used

- **Flask** — lightweight Python web app
- **Docker** — multi-stage build (builder + runtime, non-root user)
- **Jenkins** — declarative pipeline with credentials management
- **GitHub Actions** — parallel CI with Docker Buildx + layer caching
- **DockerHub** — image registry

---

## Run Locally

```bash
# Option 1: Docker Compose
docker-compose up --build

# Option 2: Docker directly
docker build -t showcase-app .
docker run -p 5000:5000 showcase-app

# Option 3: Python
pip install -r app/requirements.txt
python app/app.py
```

Then hit:
- `http://localhost:5000/` — app info
- `http://localhost:5000/health` — health check
- `http://localhost:5000/info` — pipeline info

---

## Jenkins Setup

1. Create a **Pipeline** job in Jenkins
2. Point it to this repo, set script path to `1-docker-cicd/Jenkinsfile`
3. Add a credential named `dockerhub-credentials` (Username + Password)
4. Trigger a build — done!

---

## GitHub Actions Setup

1. Go to **Settings → Secrets → Actions** in your GitHub repo
2. Add:
   - `DOCKERHUB_USERNAME` — your DockerHub username
   - `DOCKERHUB_TOKEN` — your DockerHub access token
3. Push to `main` — pipeline triggers automatically

---

## Docker Image Tags

Each build produces 3 tags:

| Tag | Example | Purpose |
|-----|---------|---------|
| `latest` | `user/app:latest` | Always points to newest |
| `build number` | `user/app:42` | Jenkins/GHA run number |
| `git sha` | `user/app:a1b2c3d4` | Exact commit traceability |

---

## Key Design Decisions

- **Multi-stage Dockerfile** — keeps final image slim (no build tools in prod)
- **Non-root user** — security best practice
- **HEALTHCHECK** in Dockerfile — works with Kubernetes liveness probes
- **Push only on `main`** — PRs only build & test, never push
- **Layer caching** in GitHub Actions — faster builds via `cache-from: type=gha`
