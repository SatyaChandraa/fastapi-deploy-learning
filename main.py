from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "I can do anything now with CI/CD setup done successfully  pip🚀"}