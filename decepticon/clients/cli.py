import click
from rich.console import Console
from runtime.agent_graph import build_workflow

console = Console()

@click.group(invoke_without_command=True)
@click.pass_context
def main(ctx):
    """Decepticon Terminal CLI."""
    if ctx.invoked_subcommand is None:
        console.print("[bold red]Decepticon Interactive Red Team CLI[/bold red]")
        target = click.prompt("Enter authorized target IP/domain")
        
        app = build_workflow()
        initial_state = {
            "target": target,
            "roe_approved": True,
            "current_phase": "recon",
            "findings": [],
            "session_id": "redteam_sess_1"
        }
        
        for event in app.stream(initial_state):
            console.print(event)

@main.command()
def onboard():
    """Setup onboarding wizard."""
    console.print("[green]Running onboarding configuration wizard...[/green]")
    profile = click.prompt("Select model profile", type=click.Choice(["eco", "max", "test"]), default="eco")
    console.print(f"Profile set to: [bold]{profile}[/bold]")

if __name__ == "__main__":
    main()
