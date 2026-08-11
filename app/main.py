from fastapi import FastAPI

app = FastAPI(
    title="Smart Grid Load Balancing API",
    description="API for smart grid monitoring and load balancing.",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Smart Grid API is running successfully"
    }