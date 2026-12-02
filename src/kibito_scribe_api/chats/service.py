from collections.abc import AsyncIterator
from uuid import UUID

from kibito_scribe_agent.domain.events import StreamEvent

from kibito_scribe_api.chats.agent import ChatAgent


class ChatService:
    """Chat use cases.

    Methods:
        send_message: sends a user message and returns the answer stream.
    """

    def __init__(self, agent: ChatAgent) -> None:
        self._agent = agent

    def send_message(self, *, chat_id: UUID, text: str) -> AsyncIterator[StreamEvent]:
        """Sends a user message and returns the answer stream.

        Args:
            chat_id: conversation identifier.
            text: message content.

        Return:
            Async iterator of contract events.
        """
        return self._agent.stream(chat_id=chat_id, message=text)
