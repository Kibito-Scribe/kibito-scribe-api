from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Settings read from environment variables prefixed with KIBITO_.

    Attributes:
        llm_model: model in the "provider:model" format.
        llm_api_key: provider API key; None for providers that need no key.
        cors_origins: origins allowed to call the API from the browser.
    """

    model_config = SettingsConfigDict(env_file=".env", env_prefix="KIBITO_")

    llm_model: str
    llm_api_key: SecretStr | None = None
    cors_origins: list[str] = ["http://localhost:5173"]