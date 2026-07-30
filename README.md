# AI Coding Agent

An AI-powered coding agent that analyzes a Node.js repository, creates an implementation plan from a natural language request, modifies the required files using an LLM, and generates release notes.

## Features

- Explore a repository automatically
- Generate a structured repository summary
- Create an implementation plan using Gemini
- Modify only the required files
- Create backups before modifying files
- Generate release notes after completion

## Requirements

- Python 3.10+
- Google Gemini API Key

## Installation

Clone the repository:

```bash
git clone <repository-url>
cd ai-coding-agent
```

Create a virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file:

```text
GEMINI_API_KEY=your_api_key_here
```

## Usage

```bash
python3 main.py \
  --repo ../node-easy-notes-app \
  --request "Improve the application so users can better organise and search their notes."
```

## Workflow

1. Explore repository
2. Generate repository summary
3. Create execution plan
4. Modify required files
5. Generate release notes

## Project Structure

```
main.py
explorer.py
planner.py
modifier.py
summarizer.py
llm.py
models.py
prompts.py
requirements.txt
README.md
```

## Notes

- Original files are backed up before modification.
- Only files selected in the execution plan are modified.
- The agent expects a Node.js repository as input.