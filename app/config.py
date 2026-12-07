from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)  # BaseSettings: É a classe do Pydantic que sabe buscar os valores automaticamente.


class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    ALGORITHM: str
    ACCESS_TOKEN_EXPIRE_MINUTES: int
    REFRESH_TOKEN_EXPIRE_MINUTES: int

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")
    # É o comando que avisa o Pydantic: "Ei, procure os valores dessas variáveis dentro do arquivo .env que está na raiz".


settings = Settings()
