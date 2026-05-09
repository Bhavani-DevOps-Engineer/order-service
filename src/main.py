from fastapi import FastAPI
from src.controllers.order_controller import router

app = FastAPI()

app.include_router(router, prefix="/orders")


@app.get("/health")
def health():
    return {"status": "Order service running"}
