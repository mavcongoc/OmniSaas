from fastapi import APIRouter
from omniagent.db import ping_db

router = APIRouter()


@router.get("/health")
async def health_check():
    await ping_db()
    return {"status": "ok"}
