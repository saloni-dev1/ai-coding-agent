from pathlib import Path
import re

from llm import LLMClient
from models import RepositorySummary, ExecutionPlan


class Modifier:

    def __init__(self):
        self.llm = LLMClient()

    def modify_repository(
        self,
        repo_path: str,
        summary: RepositorySummary,
        plan: ExecutionPlan,
    ):

        repo = Path(repo_path)
        modified_files = []

        for relative_path in plan.files_to_modify:

            file_path = repo / relative_path

            # If the planner returned only the filename, search the repository
            if not file_path.exists():
                matches = list(repo.rglob(relative_path))
                if matches:
                    file_path = matches[0]

            if not file_path.exists():
                print(f"❌ Skipping {relative_path} (File not found)")
                continue

            print(f"\n🔹 Modifying {relative_path}")

            original_code = file_path.read_text(encoding="utf-8")

            prompt = f"""
You are a senior Node.js backend engineer.

Repository Summary

Project:
{summary.project_name}

Framework:
{summary.framework}

Database:
{summary.database}

Models:
{summary.models}

Controllers:
{summary.controllers}

Routes:
{summary.routes}

Goal

{plan.goal}

Implementation Plan

{plan.implementation}

Current File

Path:
{relative_path}

Current Code

{original_code}

Instructions

- Modify ONLY this file.
- Preserve all existing functionality.
- Implement only the requested feature.
- Return the COMPLETE updated file.
- Do NOT explain anything.
- Do NOT use markdown.
- Do NOT use triple backticks.
- Return only valid JavaScript.
"""

            updated_code = self.llm.generate(prompt)

            # Extract JavaScript from markdown if Gemini returns it
            match = re.search(
                r"```(?:javascript|js)?\n(.*?)```",
                updated_code,
                re.DOTALL,
            )

            if match:
                updated_code = match.group(1).strip()

            # Remove markdown remnants
            updated_code = (
                updated_code
                .replace("```javascript", "")
                .replace("```js", "")
                .replace("```", "")
                .strip()
            )

            # Remove common Gemini introductions
            updated_code = re.sub(
                r"^Here is.*?\n",
                "",
                updated_code,
                flags=re.IGNORECASE | re.DOTALL,
            )

            updated_code = re.sub(
                r"^Updated.*?\n",
                "",
                updated_code,
                flags=re.IGNORECASE,
            )

            updated_code = re.sub(
                r"^###.*?\n",
                "",
                updated_code,
                flags=re.MULTILINE,
            )

            # Basic validation
            if (
                "Here is" in updated_code
                or "updated file" in updated_code.lower()
            ):
                print(f"❌ Gemini returned explanation instead of code for {relative_path}")
                continue

            # Backup original file
            backup_file = file_path.with_suffix(file_path.suffix + ".bak")
            backup_file.write_text(original_code, encoding="utf-8")

            # Save updated file
            file_path.write_text(updated_code, encoding="utf-8")

            modified_files.append(relative_path)

            print(f"✅ Updated {relative_path}")

        return modified_files