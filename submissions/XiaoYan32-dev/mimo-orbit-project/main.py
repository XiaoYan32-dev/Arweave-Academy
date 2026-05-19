"""
MiMo Smart Commit - AI-Powered Git Commit Message Generator
Uses Xiaomi MiMo API to generate meaningful commit messages from git diffs.
"""

import os
import subprocess
import sys
from dotenv import load_dotenv
from openai import OpenAI
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Confirm

load_dotenv()
console = Console()

SYSTEM_PROMPT = """You are a helpful assistant that generates concise and meaningful git commit messages.
Given a git diff, generate a commit message following Conventional Commits format:
- feat: for new features
- fix: for bug fixes
- docs: for documentation changes
- refactor: for code refactoring
- style: for formatting changes
- test: for adding tests
- chore: for maintenance tasks

Rules:
1. Keep the subject line under 72 characters
2. Use imperative mood ("add" not "added")
3. Be specific but concise
4. If multiple changes, use bullet points in the body
"""


def get_mimo_client() -> OpenAI:
    """Initialize MiMo API client via OpenAI-compatible interface."""
    api_key = os.getenv("MIMO_API_KEY")
    base_url = os.getenv("MIMO_BASE_URL", "https://api.mimo.xiaomi.com/v1")

    if not api_key:
        console.print("[red]Error: MIMO_API_KEY not set in .env file[/red]")
        sys.exit(1)

    return OpenAI(api_key=api_key, base_url=base_url)


def get_git_diff() -> str:
    """Get the staged git diff."""
    try:
        result = subprocess.run(
            ["git", "diff", "--cached"],
            capture_output=True,
            text=True,
            check=True,
        )
        if not result.stdout.strip():
            # Try unstaged diff if no staged changes
            result = subprocess.run(
                ["git", "diff"],
                capture_output=True,
                text=True,
                check=True,
            )
        return result.stdout.strip()
    except subprocess.CalledProcessError:
        console.print("[red]Error: Not a git repository or git not installed[/red]")
        sys.exit(1)


def generate_commit_message(client: OpenAI, diff: str) -> str:
    """Generate commit message using MiMo API."""
    # Truncate diff if too long (keep first 3000 chars)
    if len(diff) > 3000:
        diff = diff[:3000] + "\n... (truncated)"

    response = client.chat.completions.create(
        model="MiMo-V2.5",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Generate a commit message for this diff:\n\n{diff}"},
        ],
        temperature=0.3,
        max_tokens=200,
    )

    return response.choices[0].message.content.strip()


def main():
    console.print(Panel.fit(
        "[bold cyan]MiMo Smart Commit[/bold cyan]\n"
        "AI-Powered Git Commit Message Generator",
        border_style="cyan",
    ))

    # Get git diff
    diff = get_git_diff()
    if not diff:
        console.print("[yellow]No changes detected. Stage your changes first.[/yellow]")
        console.print("  git add <files>")
        sys.exit(0)

    console.print(f"\n[dim]Analyzing {len(diff.splitlines())} lines of changes...[/dim]\n")

    # Generate commit message
    client = get_mimo_client()
    message = generate_commit_message(client, diff)

    # Display result
    console.print(Panel(message, title="Generated Commit Message", border_style="green"))

    # Ask user to confirm
    if Confirm.ask("\nUse this commit message?"):
        subprocess.run(["git", "commit", "-m", message], check=True)
        console.print("[green]Committed successfully![/green]")
    else:
        console.print("[yellow]Commit cancelled.[/yellow]")


if __name__ == "__main__":
    main()
