from fastapi import FastAPI

app = FastAPI(title="Nexus AI Analytics Platform", version="0.1.1")


@app.get("/")
def home():
    return {"message": "Welcome to Nexus AI Analytics Platform"}


@app.get("/health")
def health():
    return {"status": "healthy", "version": "0.1.1"}
