from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
from core.orchestrator import Orchestrator

app = FastAPI(title="Nova Docs Architect")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory storage for demo (use Redis/DB in production)
active_projects = {}


class ProjectInput(BaseModel):
    idea: str
    attachments: Optional[List[str]] = []


@app.post("/api/projects/start")
def start_project(input: ProjectInput):
    orch = Orchestrator()
    project_id = f"proj_{len(active_projects)}"
    active_projects[project_id] = orch

    # Run first step
    state = orch.start_project(input.idea, input.attachments)
    return {"project_id": project_id, "state": state}


@app.post("/api/projects/{project_id}/next")
def next_step(project_id: str):
    if project_id not in active_projects:
        raise HTTPException(status_code=404, detail="Project not found")

    orch = active_projects[project_id]
    state = orch.execute_step()
    return {"state": state}


@app.get("/api/projects/{project_id}")
def get_state(project_id: str):
    if project_id not in active_projects:
        raise HTTPException(status_code=404, detail="Project not found")
    return {"state": active_projects[project_id].state}
