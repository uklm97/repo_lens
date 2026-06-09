import os
import httpx
from loguru import logger

class RepoAnalyzer:
    def __init__(self, base_path: str):
        """Initializes the edge analyzer engine targeting the local project space."""
        self.base_path = os.path.abspath(base_path)
        self.ollama_url = "http://localhost:11434/api/generate"
        self.ollama_model = "qwen2.5-coder:7b"

    def scan_repo(self) -> list:
        """Recursively scans the directory for Python source files, filtering out build assets."""
        python_files = []
        # Standard developer exclusion sets to protect memory and runtime processing loops
        exclude_dirs = {'.git', '.venv', '__pycache__', 'build', 'dist', '.egg-info', '.cursor'}
        
        for root, dirs, files in os.walk(self.base_path):
            # Prune hidden/system paths dynamically in place
            dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith('.')]
            
            for file in files:
                if file.endswith('.py'):
                    full_path = os.path.join(root, file)
                    # Convert absolute system paths to relative paths for cleaner AI prompt reporting
                    relative_path = os.path.relpath(full_path, self.base_path)
                    python_files.append(relative_path)
                    
        return python_files

    async def analyze_file_locally(self, relative_path: str) -> dict:
        """Reads a local source file and leverages a native SLM to generate a granular summary block."""
        full_path = os.path.join(self.base_path, relative_path)
        logger.info(f"Analyzing local file: {relative_path}")

        try:
            with open(full_path, 'r', encoding='utf-8') as f:
                content = f.read()
        except Exception as e:
            logger.error(f"Failed to read file contents at {relative_path}: {e}")
            return {"file": relative_path, "summary": f"Unreadable system asset: {e}"}

        # FIX: Explicitly strip out triple backticks from the code content 
        # so it doesn't break the LLM's incoming markdown parsing boundaries!
        safe_content = content.replace("```", "'''")

        prompt = (
            f"Analyze the following Python code asset and provide a concise 2-sentence summary of its primary engineering responsibility:\n\n"
            f"Code Content:\n{safe_content}\n"
        )

        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    self.ollama_url, 
                    json={"model": self.ollama_model, "prompt": prompt, "stream": False}, 
                    timeout=30.0
                )
                
                if response.status_code != 200:
                    return {"file": relative_path, "summary": "Local engine busy."}
                    
                result = response.json()
                return {"file": relative_path, "summary": result.get("response", "No summary generated.")}
            except Exception as e:
                logger.error(f"Error analyzing file {relative_path}: {e}")
                return {"file": relative_path, "summary": f"Error during local analysis: {e}"}
    async def generate_local_global_report(self, repo_summary: list) -> str:
        """Fallback synthesis: Uses the local Ollama instance to combine file briefs into a macro critique."""
        formatted_summary = "\n".join([f"- File: {item['file']}\n  Summary: {item['summary']}" for item in repo_summary])
        
        prompt = (
            "You are an elite principal software architect. Review this high-level map of a code repository "
            "and generate a highly polished markdown report containing:\n"
            "1. Architectural Overview (how these files conceptually relate to each other)\n"
            "2. Potential Design Pattern suggestions or structural bottlenecks\n"
            "3. Security/Scalability areas of focus.\n\n"
            f"Repository Structural Context:\n{formatted_summary}"
        )
        
        async with httpx.AsyncClient() as client:
            try:
                response = await client.post(
                    self.ollama_url,
                    json={
                        "model": self.ollama_model, 
                        "prompt": prompt, 
                        "stream": False
                    },
                    timeout=None  # Keeps the connection open while your Mac compiles the report
                )
                
                # Check if the server returned an error status code
                if response.status_code != 200:
                    logger.error(f"Ollama server returned error code {response.status_code}: {response.text}")
                    return f"Ollama API Error: Server returned status code {response.status_code}"

                result = response.json()
                return result.get("response", "Failed to compile report locally.")
                
            except Exception as e:
                logger.error(f"Local macro synthesis network call failed: {e}")
                return f"Error executing local macro summary: {e}"