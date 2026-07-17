from pydantic import BaseModel


class Settings(BaseModel):
    service_name: str = "devsecops-api"
    environment: str = "local"
    version: str = "0.1.0"


settings = Settings()
