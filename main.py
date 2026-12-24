from fastapi import FastAPI

app = FastAPI(
    title="FastAPI Deploy Learning",
    description=(
        "Minimal FastAPI service deployed to AWS ECR and EC2 via Docker and GitHub Actions."
    ),
    version="0.1.0",
)


@app.get("/")
def read_root() -> dict[str, str]:
    return {
        "service": "fastapi-deploy-learning",
        "status": "ok",
        "message": "FastAPI service deployed via Docker, AWS ECR, EC2, and GitHub Actions.",
    }


@app.get("/health")
def health_check() -> dict[str, str]:
    return {"status": "healthy"}
