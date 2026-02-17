from typing import Dict, Any, Callable
from agents.research_agent import ResearchAgent
from agents.drafting_agent import DraftingAgent
from agents.review_agent import ReviewAgent
from agents.next_steps_agent import NextStepsAgent


class Orchestrator:
    def __init__(self):
        self.state = {
            "step": "idle",
            "project_idea": "",
            "research_data": None,
            "draft_data": None,
            "review_data": None,
            "final_plan": None,
            "logs": []
        }

        self.agents = {
            "research": ResearchAgent(),
            "drafting": DraftingAgent(),
            "review": ReviewAgent(),
            "next_steps": NextStepsAgent()
        }

        self.step_handlers: Dict[str, Callable] = {
            "research": self._run_research,
            "drafting": self._run_drafting,
            "review": self._run_review,
            "next_steps": self._run_next_steps
        }

    def start_project(self, idea: str, attachments: list = None):
        self.state["project_idea"] = idea
        self.state["attachments"] = attachments or []
        self.state["step"] = "research"
        self._log(f"Project started: {idea}")
        return self.execute_step()

    def execute_step(self):
        current_step = self.state["step"]
        if current_step == "completed":
            return self.state

        if current_step in self.step_handlers:
            try:
                self._log(f"Executing step: {current_step}")
                self.step_handlers[current_step]()
            except Exception as e:
                self._log(f"Error in {current_step}: {str(e)}", level="error")
                self.state["step"] = "error"
        return self.state

    def _run_research(self):
        result = self.agents["research"].think_and_act(self.state)
        if result["status"] == "success":
            self.state["research_data"] = result["data"]
            self.state["step"] = "drafting"
        else:
            raise Exception(result.get("message"))

    def _run_drafting(self):
        result = self.agents["drafting"].think_and_act(self.state)
        if result["status"] == "success":
            self.state["draft_data"] = result["data"]
            self.state["step"] = "review"
        else:
            raise Exception("Drafting failed")

    def _run_review(self):
        result = self.agents["review"].think_and_act(self.state)
        if result["status"] == "success":
            self.state["review_data"] = result["data"]
            self.state["step"] = "next_steps"
        else:
            raise Exception("Review failed")

    def _run_next_steps(self):
        result = self.agents["next_steps"].think_and_act(self.state)
        if result["status"] == "success":
            self.state["final_plan"] = result["data"]
            self.state["step"] = "completed"
        else:
            raise Exception("Planning failed")

    def _log(self, message: str, level: str = "info"):
        self.state["logs"].append({"level": level, "message": message})
        print(f"[{level.upper()}] {message}")
