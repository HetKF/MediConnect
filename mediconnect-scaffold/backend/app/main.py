from fastapi import FastAPI

app = FastAPI(title="MediConnect API")

@app.get("/health")
def health():
    return {"status": "ok"}
