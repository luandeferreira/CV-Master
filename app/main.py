
from fastapi import FastAPI
from app.api import endpoints

app = FastAPI(title="CV Master API", version="1.0.0")

app.include_router(endpoints.router)
