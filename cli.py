import click
import subprocess

# --- Entry Point ---

@click.group()
@click.option('--debug/--no-debug', default=False)
@click.pass_context
def main(ctx, debug):
    # Initialize a setting object
    ctx.ensure_object(dict)
    ctx.obj['DEBUG'] = debug
    if debug:
        click.echo("Debug mode is ON")

# --- Testing with Subprocess ---

@main.command()
@click.pass_context
def test(ctx):
    """ Run PyTest via subprocess"""
    click.echo("Running project tests...")
    # This actually calls the pytest command in your terminal

    try:
        subprocess.run(["pytest"], check=True)
    except FileNotFoundError:
        click.echo("Error: pytest not found. Is it installed?")

# --- Shared Logic Example ---

@main.group()
def infra():
    """Infrastructure management."""
    pass

@infra.command()
@click.pass_context
def status(ctx):
    """Check infra status (inherits debug flag)."""
    if ctx.obj['DEBUG']:
        click.echo("Fetching deep telemetry for infrastructure...")
    click.echo("Infrastructure is: ONLINE")

@main.command()
@click.option('--dry-run', is_flag=True, help="Simulate the deployment.")
def deploy(dry_run):
    """Deploy application to production."""
    if dry_run:
        click.secho("DRY RUN: No changes will be made.", fg='yellow')
    else:
        click.secho("DEPLOYING TO PROD...", fg='green', bold=True)

if __name__ == "__main__":
    main()