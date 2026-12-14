"""CLI interface via Typer."""

import typer

app = typer.Typer(
    name="pqc-assurance",
    help="Verifiable cryptographic inventory and PQC migration assurance engine.",
)


@app.command("scan-tls")
def scan_tls(
    target: str = typer.Argument(..., help="Host:port to scan (e.g. example.com:443)"),
    output: str = typer.Option(None, "--output", "-o", help="Write results to file (JSON)"),
) -> None:
    """Scan a TLS endpoint and emit trust-labeled cryptographic assets."""
    typer.echo(f"Scanning TLS endpoint: {target}")
    raise typer.Exit(code=1)  # TODO: implement


@app.command("generate-cbom")
def generate_cbom(
    output: str = typer.Option("cbom.json", "--output", "-o", help="Output file path"),
) -> None:
    """Generate a trust-labeled CycloneDX CBOM from stored scan results."""
    typer.echo(f"Generating CBOM → {output}")
    raise typer.Exit(code=1)  # TODO: implement


@app.command("mcp")
def run_mcp() -> None:
    """Start the MCP server for agent-native access."""
    typer.echo("Starting MCP server...")
    raise typer.Exit(code=1)  # TODO: implement


if __name__ == "__main__":
    app()
