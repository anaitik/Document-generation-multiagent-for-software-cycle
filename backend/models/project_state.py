from typing import Any, List, Optional
from pydantic import BaseModel


class LogEntry(BaseModel):
    level: str
    message: str


class ProjectInput(BaseModel):
    idea: str
    attachments: Optional[List[str]] = []


class ProjectState(BaseModel):
    step: str
    project_idea: str
    research_data: Optional[Any] = None
    draft_data: Optional[Any] = None
    review_data: Optional[Any] = None
    final_plan: Optional[Any] = None
    logs: List[LogEntry] = []

    class Config:
        extra = "allow"
