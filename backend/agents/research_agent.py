import json
from agents.base_agent import BaseAgent


class ResearchAgent(BaseAgent):
    def __init__(self):
        super().__init__(
            name="ResearchAgent",
            system_prompt="""You are a Research Agent. Your goal is to gather comprehensive information about a project topic.
            Analyze the input and generate a structured JSON object containing:
            - 'summary': A brief overview of the topic.
            - 'key_technologies': List of relevant technologies.
            - 'market_analysis': Brief market context.
            - 'resources': List of URLs or document references (simulated).

            Output ONLY valid JSON."""
        )

    def _prepare_messages(self, context: dict):
        project_idea = context.get("project_idea", "")
        attachments = context.get("attachments", [])  # List of "file names"

        content = f"Research the following project idea: {project_idea}."
        if attachments:
            content += f" Consider these attached documents: {', '.join(attachments)}."

        return [{"role": "user", "content": [{"text": content}]}]

    def _parse_output(self, output: str, context: dict):
        try:
            # Clean potential markdown code blocks
            clean_json = output.replace("```json", "").replace("```", "").strip()
            data = json.loads(clean_json)
            return {"status": "success", "data": data, "agent": self.name}
        except json.JSONDecodeError:
            return {"status": "error", "message": "Failed to parse research JSON", "raw": output}
