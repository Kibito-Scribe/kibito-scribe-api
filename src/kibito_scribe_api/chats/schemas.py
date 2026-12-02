from pydantic import BaseModel, Field


class SendMessage(BaseModel):
    """Message sent by the user.

    Attributes:
        text: message content.
    """

    text: str = Field(min_length=1, max_length=8000)