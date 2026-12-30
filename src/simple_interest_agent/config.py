from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

class Config(BaseSettings):
    anthropic_api_key: SecretStr
    model_config = SettingsConfigDict(env_file=".env",extra="ignore")

config = Config()
