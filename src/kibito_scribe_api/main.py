from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from kibito_scribe_agent.agent import create_kibito_agent
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.memory import InMemorySaver

from kibito_scribe_api.chats.router import router as chats_router
from kibito_scribe_api.core.settings import Settings


def dev() -> None:
    """Runs the API with auto-reload for local development."""
    uvicorn.run(
        "kibito_scribe_api.main:create_app", factory=True, reload=True, port=8000
    )


def create_app() -> FastAPI:
    """Creates the application with agent, CORS and routes.

    Return:
        Configured FastAPI application.
    """
    settings = Settings()  # pyright: ignore[reportCallIssue]

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncIterator[None]:
        api_key = (
            settings.llm_api_key.get_secret_value() if settings.llm_api_key else None
        )
        model = init_chat_model(settings.llm_model, api_key=api_key)
        app.state.agent = create_kibito_agent(model, checkpointer=InMemorySaver())
        yield

    app = FastAPI(title="kibito-scribe-api", lifespan=lifespan)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    app.include_router(chats_router)
    return app
