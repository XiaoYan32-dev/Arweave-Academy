"""
MiMo Smart Commit - DEMO MODE
Simulates the tool output for demonstration purposes.
"""

import time
from rich.console import Console
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()


def main():
    # Header
    console.print()
    console.print(Panel.fit(
        "[bold cyan]MiMo Smart Commit[/bold cyan]\n"
        "[dim]AI-Powered Git Commit Message Generator[/dim]\n"
        "[dim]Powered by Xiaomi MiMo-V2.5[/dim]",
        border_style="cyan",
    ))
    console.print()

    # Simulated diff info
    console.print("[bold white]📂 Repository:[/bold white] /home/user/my-project")
    console.print("[bold white]📝 Staged files:[/bold white] auth.py (new file)")
    console.print(f"[bold white]📊 Changes:[/bold white] +38 lines added\n")

    # Show snippet of diff
    console.print(Panel(
        "[green]+[/green] [dim]import jwt, bcrypt[/dim]\n"
        "[green]+[/green] [dim]def hash_password(password: str) -> str:[/dim]\n"
        "[green]+[/green] [dim]def verify_password(password: str, hashed: str) -> bool:[/dim]\n"
        "[green]+[/green] [dim]def create_token(user_id: int, email: str) -> str:[/dim]\n"
        "[green]+[/green] [dim]def decode_token(token: str) -> dict:[/dim]\n"
        "[dim]  ... (38 lines total)[/dim]",
        title="[bold]Git Diff Preview[/bold]",
        border_style="dim",
    ))

    # Simulate API call
    console.print()
    with Progress(
        SpinnerColumn(),
        TextColumn("[bold blue]Sending diff to MiMo-V2.5 API..."),
        console=console,
    ) as progress:
        progress.add_task("", total=None)
        time.sleep(2)

    console.print("[green]✓[/green] Response received (847 tokens used)\n")

    # Generated commit message
    commit_msg = "feat(auth): add user authentication module with JWT tokens"
    commit_body = (
        "- Add password hashing with bcrypt\n"
        "- Add JWT token creation with configurable expiry\n"
        "- Add token decode/validation with error handling"
    )

    console.print(Panel(
        f"[bold green]{commit_msg}[/bold green]\n\n{commit_body}",
        title="[bold]✨ Generated Commit Message[/bold]",
        border_style="green",
    ))

    # Confirmation prompt (simulated)
    console.print()
    console.print("[bold white]Use this commit message? [y/n]:[/bold white] [green]y[/green]")
    console.print()
    console.print("[bold green]✓ Committed successfully![/bold green]")
    console.print("[dim]  → git commit -m 'feat(auth): add user authentication module with JWT tokens'[/dim]")
    console.print()

    # Footer stats
    console.print(Panel(
        "[bold]Session Stats[/bold]\n"
        "├── Model: MiMo-V2.5\n"
        "├── Tokens used: 847 (input: 612, output: 235)\n"
        "├── Response time: 1.8s\n"
        "└── Cost: Free (MiMo Orbit 100T Grant)",
        border_style="dim",
    ))


if __name__ == "__main__":
    main()
