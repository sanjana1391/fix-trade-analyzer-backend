from fastapi import APIRouter

router = APIRouter()

@router.get("/health")
def health_check():
    return {
        "status": "UP",
        "service": "FIX Trade Log Analyzer",
        "version": "0.1.0"
    }
