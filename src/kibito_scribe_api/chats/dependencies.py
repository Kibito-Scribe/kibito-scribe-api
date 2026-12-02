from typing import Annotated

from fastapi import Depends, Request

from kibito_scribe_api.chats.agent import KibitoAgentAdapter
from kibito_scribe_api.chats.service import ChatService


def get_chat_service(request: Request) -> ChatService:
    """Builds the chat service from application-wide resources.

    Args:
        request: current request.

    Return:
        Chat service.
    """
    return ChatService(KibitoAgentAdapter(request.app.state.agent))


ChatServiceDep = Annotated[ChatService, Depends(get_chat_service)]