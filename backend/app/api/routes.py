from fastapi import APIRouter
from app.api import auth

router = APIRouter(prefix="/api")
router.include_router(auth.router)

@router.get("/health", tags=["system"])
def health():
    return {"status": "ok", "service": "Trading Intelligence Journal"}
