import json
from agents.base_agent import BaseAgent


class ReviewAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ReviewAgent",
            system_prompt="""You are a Review Agent. Analyze the draft document for grammar, clarity, and consistency.
            Output a JSON object with:
            - 'score': 1-10 rating
            - 'suggestions': List of improvements
            - 'revised_draft': The full improved text."""
        )

    def _prepare_messages(self, context: dict):
        draft = context.get("draft_data", {})
        return [{"role": "user", "content": [{"text": f"Review this draft: {json.dumps(draft)}"}]}]

    def _parse_output(self, output: str, context: dict):
        try:
            clean_json = output.replace("```json", "").replace("```", "").strip()
            return {"status": "success", "data": json.loads(clean_json), "agent": self.name}
        except Exception as e:
            return {"status": "error", "message": str(e)}
