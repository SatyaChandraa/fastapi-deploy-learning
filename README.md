# FastAPI Deploy Learning

Minimal FastAPI service containerized with Docker and deployed to AWS ECR + EC2 using GitHub Actions.

## Pipeline Overview

```mermaid
flowchart LR
    A[PR or Push to main] --> B[CI: Ruff + Pytest + Docker Build]
    B -->|Manual trigger on main| C[Build & Push to AWS ECR<br/>tag: git SHA + latest]
    C --> D[Deploy Container to EC2]
    D --> E[Verify /health]
```

## Endpoints

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Returns basic service metadata and status |
| `GET` | `/health` | Lightweight liveness/readiness check |

## Local Development

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements-dev.txt
uvicorn main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive OpenAPI documentation.

## Checks & Tests

```bash
ruff check .
ruff format --check .
pytest -v
```

## Docker

```bash
docker build -t fastapi-deploy-learning .
docker run --rm -p 8000:8000 fastapi-deploy-learning
```

## GitHub Actions Configuration

Required repository secrets:

| Secret | Purpose |
| --- | --- |
| `AWS_ACCESS_KEY_ID` | IAM access key with ECR push permissions |
| `AWS_SECRET_ACCESS_KEY` | IAM secret key |
| `AWS_REGION` | AWS region hosting the ECR repository |
| `EC2_HOST` | Public hostname or IP of the target EC2 instance |
| `EC2_USER` | SSH user on the EC2 instance |
| `EC2_SSH_KEY` | Private SSH key for deployment |

The `deploy` job runs **only when triggered manually** (`workflow_dispatch` on `main`), so merges and pushes run CI checks only and never incur AWS charges. The ECR registry URL is resolved dynamically via `aws-actions/amazon-ecr-login`, so no AWS account ID is hardcoded in the workflow.

## Rollback

Every deployment pushes both the commit SHA tag (`:<git-sha>`) and `:latest`. To roll back on EC2, re-run the container using a previous commit SHA tag:

```bash
docker rm -f fastapi-container
docker run -d --restart unless-stopped -p 8000:8000 --name fastapi-container <registry>/fastapi-app:<previous-sha>
```

## Next Hardening Steps

- Replace static IAM access keys with GitHub Actions OIDC (`id-token: write`) and a scoped IAM role.
- Put a reverse proxy (Caddy/Nginx) with TLS in front of port `8000`, or move to ECS Fargate / App Runner.
- Pin GitHub Actions to full commit SHAs and add automated dependency/container scanning (e.g., Dependabot + Trivy).
