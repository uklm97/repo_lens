import asyncio
import click
import os
from loguru import logger
from repo_lens.analyzer import RepoAnalyzer
from repo_lens.cloud_client import OpenRouterClient

@click.command()
@click.option('--path', default='.', help='Path to the local repository you want to analyze')
@click.option('--engine', default='gemini', type=click.Choice(['gemini', 'ollama']), help='The brain engine to use for the final architectural overview')
def main(path, engine):
    """Repo-Lens AI: A high-performance hybrid local/cloud codebase reviewer."""
    absolute_path = os.path.abspath(path)
    if not os.path.exists(absolute_path):
        click.echo(f"Error: Path {absolute_path} does not exist.")
        return

    click.echo(f"🔍 Starting Lens on: {absolute_path} [Engine: {engine}]")
    asyncio.run(run_pipeline(absolute_path, engine))

async def run_pipeline(path, engine):
    analyzer = RepoAnalyzer(base_path=path)
    
    # Scan and aggregate local files
    files = analyzer.scan_repo()
    click.echo(f"Found {len(files)} Python files to review locally.")
    
    # FIX: Create a semaphore to limit concurrent requests to Ollama to 2 at a time.
    # This prevents your local hardware from rejecting simultaneous requests.
    sem = asyncio.Semaphore(2)

    async def throttled_analysis(file_path):
        async with sem:
            return await analyzer.analyze_file_locally(file_path)
    
    # Run the throttled tasks
    tasks = [throttled_analysis(f) for f in files]
    local_results = await asyncio.gather(*tasks)
    click.echo("🧠 Local tracking complete.")

    # Route logic based on selected --engine flag
    if engine == 'gemini':
        click.echo("☁️ Synthesizing global architectural report via Google AI Studio...")
        coordinator = OpenRouterClient()
        report = await coordinator.generate_global_report(local_results)
    else:
        click.echo("💻 Synthesizing global architectural report locally via Ollama...")
        report = await analyzer.generate_local_global_report(local_results)
    
    # Save output
    output_file = os.path.join(os.getcwd(), f"REPO_ARCHITECTURE_CRITIQUE_{engine.upper()}.md")
    with open(output_file, "w", encoding="utf-8") as f:
        f.write(report)
        
    click.echo(f"✨ Success! Architectural report exported to: {output_file}")

if __name__ == "__main__":
    main()