from fastapi import APIRouter

from backend.models.chat import ChatRequest
from backend.services.graph_service import graph_service

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.post("")
async def chat(request: ChatRequest):

    return await graph_service.chat(request.question)