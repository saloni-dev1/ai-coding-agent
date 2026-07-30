from llm import LLMClient
from models import ExecutionPlan


class Summarizer:

    def __init__(self):
        self.llm = LLMClient()

    def summarize(
        self,
        modified_files,
        plan: ExecutionPlan
    ):

        prompt = f"""
You are preparing release notes.

Goal

{plan.goal}

Implementation

{plan.implementation}

Modified Files

{modified_files}

Write a concise summary.

Include:

- What was implemented
- Files modified
- APIs affected
- Any assumptions

Maximum 8 bullet points.
"""

        return self.llm.generate(prompt)