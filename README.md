# FastAPI Employee API — GitLab CI/CD Practice

A beginner project for practising FastAPI, pytest, Git, GitLab CI, Docker, and CD.

## API endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API welcome |
| GET | `/health` | Health check |
| GET | `/employees` | List employees |
| GET | `/employees/{employee_id}` | Get employee |
| POST | `/employees` | Create employee |
| DELETE | `/employees/{employee_id}` | Delete employee |

Data is in memory and resets when the process restarts.

## Run locally

### Windows PowerShell
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Linux / WSL
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs

## Run tests

```bash
pytest -v
```

## Build and run Docker

```bash
docker build -t employee-api:local .
docker run --rm -p 8000:8000 employee-api:local
```

## Git basics

Replace the remote URL with your own GitLab project URL.

```bash
git init
git add .
git commit -m "Initial FastAPI employee API"
git branch -M main
git remote add origin https://gitlab.com/YOUR_USERNAME/fastapi-gitlab-ci-cd.git
git push -u origin main
```

## CI pipeline

The `.gitlab-ci.yml` runs tests, builds a Docker image (requires a GitLab runner with Docker-in-Docker/privileged support), and triggers Render deployment from `main`.

### Render CD setup
1. Deploy this repository to Render as a Docker Web Service.
2. Generate a deploy hook in the Render service settings.
3. In GitLab project Settings > CI/CD > Variables, create `RENDER_DEPLOY_HOOK` with that hook URL.
4. Push to `main` to trigger the deploy job after test/build stages succeed.

**Note:** The build job builds an image but does not push it to a registry. Render's hook triggers Render's own build/deploy from the connected repository. For registry-based deployment, extend the pipeline to push to GitLab Container Registry.

## Suggested branch workflow

```bash
git checkout -b feature/my-change
# make code and tests changes
git add .
git commit -m "Add my feature"
git push -u origin feature/my-change
# Create a Merge Request in GitLab; merge after CI passes.
```
