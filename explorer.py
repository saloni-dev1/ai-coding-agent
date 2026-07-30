from pathlib import Path
import json

from models import RepositorySummary


class RepositoryExplorer:

    def __init__(self, repo_path: str):
        self.repo = Path(repo_path)

    def read_readme(self):
        readme = self.repo / "Readme.md"

        if readme.exists():
            return readme.read_text()

        return ""

    def package_json(self):
        package = self.repo / "package.json"

        if package.exists():
            return json.loads(package.read_text())

        return {}

    def explore(self):

        package = self.package_json()

        dependencies = package.get("dependencies", {})

        framework = None
        database = None

        if "express" in dependencies:
            framework = "Express.js"

        if "mongoose" in dependencies:
            database = "MongoDB"

        models = []
        controllers = []
        routes = []
        important_files = []

        for path in self.repo.rglob("*"):

            if "node_modules" in path.parts:
                continue

            if path.name.endswith(".model.js"):
                models.append(path.name)

            elif path.name.endswith(".controller.js"):
                controllers.append(path.name)

            elif path.name.endswith(".routes.js"):
                routes.append(path.name)

            if path.name in [
                "Readme.md",
                "package.json",
                "server.js"
            ]:
                important_files.append(path.name)

        return RepositorySummary(
            project_name=self.repo.name,
            language="JavaScript",
            framework=framework,
            database=database,
            package_manager="npm",
            entry_point="server.js",
            models=models,
            controllers=controllers,
            routes=routes,
            important_files=important_files,
            readme=self.read_readme()
        )