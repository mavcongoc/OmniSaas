from fastapi import FastAPI
from omniagent.api.routers import health

app = FastAPI()

app.include_router(health.router)
