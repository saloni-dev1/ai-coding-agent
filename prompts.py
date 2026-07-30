def planner_prompt(summary, request):

    return f"""
You are an AI software architect.

Repository

{summary}

User Request

{request}

Create an execution plan.

Return ONLY valid JSON.

Use exactly this schema:

{{
  "goal": "...",
  "implementation": "...",
  "files_to_modify": [],
  "files_to_review": [],
  "risks": []
}}

Do not explain.

Do not use markdown.

Return only JSON.

Only include files that are absolutely required
to implement the requested feature.

Do NOT include documentation files,
README,
package.json,
or configuration files
unless the user's request explicitly requires them.
"""