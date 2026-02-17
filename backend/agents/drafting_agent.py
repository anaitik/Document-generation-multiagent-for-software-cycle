import json
from agents.base_agent import BaseAgent


class DraftingAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="DraftingAgent",
            system_prompt="""You are a Drafting Agent. Convert research data into a structured project document.
            The document must include:
            1. Title
            2. Executive Summary
            3. Objectives (Bullet points)
            4. Technical Requirements
            5. Resource Estimation

            Format as JSON with keys: 'title', 'sections' (list of objects with 'heading' and 'content')."""
        )

    def _prepare_messages(self, context: dict):
        research_data = context.get("research_data", {})
        return [{"role": "user", "content": [{"text": f"Draft document based on: {json.dumps(research_data)}"}]}]

    def _parse_output(self, output: str, context: dict):
        try:
            clean_json = output.replace("```json", "").replace("```", "").strip()
            return {"status": "success", "data": json.loads(clean_json), "agent": self.name}
        except Exception as e:
            return {"status": "error", "message": str(e)}
