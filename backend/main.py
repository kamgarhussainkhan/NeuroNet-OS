from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {
        "project": "NeuroNet OS",
        "status": "Running",
        "version": "0.0.1"
    }
