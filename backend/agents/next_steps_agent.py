import json
from agents.base_agent import BaseAgent


class NextStepsAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="NextStepsAgent",
            system_prompt="""You are a Project Manager Agent. Based on the final document, create a project plan.
            Output JSON with:
            - 'milestones': List of {name, deadline_estimate, description}
            - 'immediate_tasks': List of strings (actionable items for week 1)."""
        )

    def _prepare_messages(self, context: dict):
        final_doc = context.get("review_data", {})
        return [{"role": "user", "content": [{"text": f"Create plan for: {json.dumps(final_doc)}"}]}]

    def _parse_output(self, output: str, context: dict):
        try:
            clean_json = output.replace("```json", "").replace("```", "").strip()
            return {"status": "success", "data": json.loads(clean_json), "agent": self.name}
        except Exception as e:
            return {"status": "error", "message": str(e)}
