
from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(title="GitHub Profile Manager API")

app.include_router(router)
