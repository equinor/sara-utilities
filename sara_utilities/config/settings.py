from pydantic import Field
from pydantic_settings import SettingsConfigDict
from sara_workflows.settings import WorkflowSettings


class Settings(WorkflowSettings):
    model_config = SettingsConfigDict(env_prefix="SARA_UTILITIES_")

    OTEL_SERVICE_NAME: str = Field(default="sara-utilities")


settings = Settings()
