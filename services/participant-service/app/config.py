"""
Central place for anything that changes between environments
(unit / intg / accp / prod). Nothing in the rest of the app should
read os.environ directly — it should come through here, so there's
one place to see everything this service depends on.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    service_name: str = "participant-service"
    database_url: str = "postgresql://postgres:postgres@localhost:5432/participant_db"
    environment: str = "local"  # overridden to unit/intg/accp/prod via Helm values later


settings = Settings()
