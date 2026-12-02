from collections.abc import AsyncIterator
from typing import Protocol
from uuid import UUID

from kibito_scribe_agent.agent import KibitoAgent
from kibito_scribe_agent.domain.events import StreamEvent


class ChatAgent(Protocol):
    """Agent able to answer a conversation turn as a stream of events.

    Methods:
        stream: answers one turn of a chat.
    """

    def stream(self, *, chat_id: UUID, message: str) -> AsyncIterator[StreamEvent]:
        """Answers one turn of a chat.

        Args:
            chat_id: conversation identifier.
            message: user message.

        Return:
            Async iterator of contract events.
        """
        ...


class KibitoAgentAdapter:
    """ChatAgent backed by the kibito-scribe-agent library.

    Methods:
        stream: answers one turn of a chat.
    """

    def __init__(self, agent: KibitoAgent) -> None:
        self._agent = agent

    def stream(self, *, chat_id: UUID, message: str) -> AsyncIterator[StreamEvent]:
        """Answers one turn of a chat.

        Args:
            chat_id: conversation identifier, used as the agent thread_id.
            message: user message.

        Return:
            Async iterator of contract events.
        """
        return self._agent.stream(thread_id=str(chat_id), message=message)
