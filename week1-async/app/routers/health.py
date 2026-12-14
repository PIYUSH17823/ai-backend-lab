from fastapi import APIRouter, HTTPException

router = APIRouter()

@router.get("/health")
async def health():
    return {"status": "OK"}

@router.get("/health/error")
async def health_error():
    raise HTTPException(status_code=500, detail="Internal Server Error")