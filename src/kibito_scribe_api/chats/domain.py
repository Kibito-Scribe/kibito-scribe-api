from dataclasses import dataclass, field
from typing import Literal
from uuid import UUID, uuid4

from kibito_scribe_agent.shared.domain import DefaultEntity


@dataclass(frozen=True, slots=True)
class Chat(DefaultEntity):
    """Conversation owned by a user."""

    
    owner_id: str
    title: str
    id: UUID = field(default_factory=uuid4)


@dataclass(frozen=True, slots=True)
class Message(DefaultEntity):
    """Message in a conversation."""
    
    chat_id: UUID
    role: Literal["user", "assistant"]
    content: str
    citations: tuple[Citation, ...] = ()
    id: UUID = field(default_factory=uuid4)
