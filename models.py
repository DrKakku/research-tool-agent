from pydantic import BaseModel, Field


class ResearchResponse(BaseModel):
    topic: str = Field(description="The research topic.")
    summary: str = Field(description="Summary of the research findings.")
    sources: list[str] = Field(description="List of URLs used as sources for the summary.")
    tools_used: list[str] = Field(description="List of tools used to gather information.")
