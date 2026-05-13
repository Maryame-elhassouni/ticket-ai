from fastapi import FastAPI

app = FastAPI(title="Ticket AI", version="0.1.0")

@app.get("/")
def root():
    return {"message": "Ticket AI API is running"}
