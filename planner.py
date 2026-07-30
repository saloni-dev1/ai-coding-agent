import json

from llm import LLMClient
from prompts import planner_prompt
from models import ExecutionPlan


class Planner:

    def __init__(self):
        self.llm = LLMClient()

    def create_plan(self, repository_summary, user_request):

        prompt = planner_prompt(
            repository_summary.model_dump(),
            user_request
        )

        response = self.llm.generate(prompt)

        print("\n===== RAW GEMINI RESPONSE =====\n")
        print(response)

        # Remove Markdown fences if Gemini returns them
        cleaned = response.strip()

        if cleaned.startswith("```"):
            cleaned = cleaned.replace("```json", "")
            cleaned = cleaned.replace("```", "")
            cleaned = cleaned.strip()

        data = json.loads(cleaned)

        return ExecutionPlan(**data)