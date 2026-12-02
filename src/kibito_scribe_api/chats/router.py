from uuid import UUID

from fastapi import APIRouter
from sse_starlette import EventSourceResponse

from kibito_scribe_api.chats.dependencies import ChatServiceDep
from kibito_scribe_api.chats.schemas import SendMessage

router = APIRouter(prefix="/chats", tags=["chats"])


@router.post("/{chat_id}/messages")
async def send_message(
    chat_id: UUID, body: SendMessage, service: ChatServiceDep
) -> EventSourceResponse:
    """Sends a message to the agent and responds with the event stream.

    Args:
        chat_id: conversation identifier.
        body: user message.
        service: chat service.

    Return:
        SSE stream with the contract events.
    """
    events = service.send_message(chat_id=chat_id, text=body.text)

    async def sse():
        async for event in events:
            yield {"event": event.event, "data": event.model_dump_json(exclude={"event"})}

    return EventSourceResponse(sse(), ping=15)