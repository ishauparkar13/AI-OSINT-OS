from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
def health_check():
    return {
        "status": "Healthy",
        "service": "AI-OSINT-OS Backend"
    }