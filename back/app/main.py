from fastapi import FastAPI

app = FastAPI(title="E-commerce Analytics API")

@app.get("/health")
def health_check():
    return {"status": "ok"}
