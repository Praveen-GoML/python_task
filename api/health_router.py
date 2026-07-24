from fastapi import APIRouter

from services.health_service import HealthService


router = APIRouter(
    tags=["Health"]
)


service = HealthService()



@router.get("/health")
def health():

    return service.health()



@router.get("/ready")
async def ready():

    return await service.ready()