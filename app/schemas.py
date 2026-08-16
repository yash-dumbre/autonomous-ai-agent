from pydantic import BaseModel, Field


class AgentRequest(BaseModel):
    request: str = Field(
        ...,
        min_length=10,
        max_length=2000,
        description="Natural language request from the user"
    )


class AgentResponse(BaseModel):
    status: str
    plan: list[str]
    execution_log: list[str]
    reflection: str
    document_path: str