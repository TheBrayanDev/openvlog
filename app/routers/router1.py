from fastapi import APIRouter, Depends
from app.security.api_key import require_api_key
from app.models.schemas import ExecuteRequest, ExecuteResponse
from services.service import Service


router = APIRouter()


@router.post("/router1", response_model=ExecuteResponse, dependencies=[Depends(require_api_key)])
async def router1(payload: ExecuteRequest):
    """Lista de aliases de bases registradas en el archivo cifrado."""
    return await Service.execute_service(payload)
