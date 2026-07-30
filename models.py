from pydantic import BaseModel, Field
from typing import List, Optional

class RepositorySummary(BaseModel): 
    project_name: str
    language: str
    framework: Optional[str] = None
    database: Optional[str] = None
    package_manager: Optional[str] = None
    entry_point: Optional[str] = None

    models: List[str] = []
    controllers: List[str] = []
    routes: List[str] = []

    important_files: List[str] = []

    readme: str = ""


class ExecutionPlan(BaseModel):
    goal: str
    implementation: str
    files_to_modify: List[str] = Field(default_factory=list)
    files_to_review: List[str] = Field(default_factory=list)
    risks: List[str] = Field(default_factory=list)