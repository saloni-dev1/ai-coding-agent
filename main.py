import argparse

from explorer import RepositoryExplorer
from planner import Planner
from modifier import Modifier
from summarizer import Summarizer


def main():

    parser = argparse.ArgumentParser(
        description="AI Coding Agent"
    )

    parser.add_argument(
        "--repo",
        required=True,
        help="Repository path"
    )

    parser.add_argument(
        "--request",
        required=True,
        help="User product request"
    )

    args = parser.parse_args()

    print("\n==============================")
    print("Repository Exploration")
    print("==============================")

    explorer = RepositoryExplorer(args.repo)

    summary = explorer.explore()

    print(summary.model_dump_json(indent=4))

    print("\n==============================")
    print("Planning")
    print("==============================")

    planner = Planner()

    plan = planner.create_plan(
        summary,
        args.request
    )

    print(plan.model_dump_json(indent=4))

    print("\n==============================")
    print("Applying Changes")
    print("==============================")

    modifier = Modifier()

    modified_files = modifier.modify_repository(
        args.repo,
        summary,
        plan
    )

    print("\nModified Files")

    for file in modified_files:
        print(f"✔ {file}")

    print("\n==============================")
    print("Summary")
    print("==============================")

    summarizer = Summarizer()

    summary_text = summarizer.summarize(
        modified_files,
        plan
    )

    print(summary_text)


if __name__ == "__main__":
    main()