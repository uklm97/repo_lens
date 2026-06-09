# Repo-Lens AI 🔍

An intelligent repository auditing and documentation tool engineered to deliver comprehensive codebase overviews on hardware-constrained developer environments (highly optimized for 8GB Unified Memory profiles). 

Repo-Lens implements an advanced multi-agent asynchronous workflow that allows developers to toggle seamlessly between an automated **Hybrid Edge/Cloud pipeline** (using Ollama and Google AI Studio) or a completely sandboxed, air-gapped **Local Edge network**.

---

## 🏗️ Technical Architecture & Design Principles

Instead of stuffing entire raw repositories into expensive cloud contexts (which incurs massive API token overhead and leaks proprietary codebase profiles), Repo-Lens operates via a dual-stage execution layer:

```text
                  [ Local Workspace Directory ]
                                |
                                v (Parallel AST Scan Loop)
                    [ src/repo_lens/analyzer.py ]
                                |
             +------------------+------------------+
             | (Stage 1: Individual File Briefs)    |
             v                                     v
     [ Edge Engine ]                        [ Edge Engine ]
   Ollama (Local SLM)                     Ollama (Local SLM)
   qwen2.5-coder:7b                       qwen2.5-coder:7b
             |                                     |
             +------------------+------------------+
                                |
                                v (Structured Micro-Manifest Array)
                    [ src/repo_lens/main.py ]
                                |
          +---------------------+---------------------+
          | (--engine gemini)                         | (--engine ollama)
          v                                           v
[ Cloud Orchestration Layer ]               [ Local Synthesis Layer ]
    Google AI Studio                            Ollama Local Instance
    gemini-2.5-flash                            qwen2.5-coder:7b (Macro Context)
          |                                           |
          v                                           v
[ REPO_ARCHITECTURE_CRITIQUE_GEMINI.md ]   [ REPO_ARCHITECTURE_CRITIQUE_OLLAMA.md ]
```

* **Stage 1 (Isolated Map Extraction):** The analyzer parses local source assets file-by-file, sending modular context snippets to an optimized local Small Language Model (SLM). This abstracts logic boundaries without high VRAM resource strain.
* **Stage 2 (Macro Synthesis Evaluation):** The local results map into a micro-manifest array. The user can switch modes via a runtime argument to handle global architectural report aggregation securely via Google Cloud infrastructure or natively offline.

### ⚡ Concurrency & Hardware Optimization
To prevent local hardware degradation on consumer laptops, Stage 1 implements an **Asynchronous Semaphore Traffic Throttle**. By wrapping our execution hooks in a `Semaphore(2)` pool, the engine prevents microsecond request spikes from overwhelming local Ollama thread pools, guaranteeing 100% data processing reliability without dropping local network connections.

---

## 🛠️ Technology Stack & Foundations

* **Runtime & Dependency Engine:** [Astral `uv`](https://github.com/astral-sh/uv) — leverages explicit workspace synchronization, clean lockfile parity, and sub-second binary building.
* **Interface Protocol:** `Click` (Command Line Interface framework).
* **Asynchronous Engine:** `asyncio` + `httpx` for concurrent parallelized localized file evaluations.
* **Telemetry and Observability:** `loguru` structured logging.
* **Environment Security:** `python-dotenv` for local secret sanitization.

---

## 🚀 Step-by-Step Deployment Instructions

### 1. Local Prerequisites
Ensure you have [Ollama](https://ollama.com) deployed on your system and the designated coding weights pulled:
```bash
ollama pull qwen2.5-coder:7b
```

### 2. Base Project Installation
Clone this repository and leverage `uv` to instantiate the virtual runtime workspace:
```bash
git clone [https://github.com/YOUR_USERNAME/repo_lens.git](https://github.com/YOUR_USERNAME/repo_lens.git)
cd repo_lens
```

Now, initialize your package environment setup:
```bash
# Synchronize virtual package configurations cleanly
uv sync
```

### 3. Setup Secrets Security
Create a `.env` configuration file in the project root to load developer tokens safely:
```text
GEMINI_API_KEY="your_free_google_ai_studio_token_here"
```

### 4. Running the Evaluation Suite
You can compile your repository evaluations using either engine variant. The application routes findings into unique files to avoid overwriting outputs during comparisons:

```bash
# Execute via Cloud-Assisted Gemini Architecture
uv run repo-lens --path . --engine gemini

# Execute via 100% Native Offline Local Network
uv run repo-lens --path . --engine ollama
```

---

## 📊 Developer Benchmarks (8GB Mac Optimization Profile)
* **Memory Pressure Preservation:** By operating file-by-file in the analyzer stage rather than parsing a massive monolith script pool all at once, active memory pressure remains strictly green.
* **Network Isolation:** Utilizing local models for the structural text extraction loops keeps external payloads completely limited, preserving API usage rates for the final architectural evaluation.