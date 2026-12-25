# LangGraph Planning Agent

A Python project scaffold for an AI planning agent built with LangGraph and LangChain.

The repository currently provides the package entry point and dependency setup; the
`main()` function is still a placeholder and prints a welcome message.

## Technology Stack

- Python 3.11+
- LangGraph for agent workflows and state transitions
- LangChain Core and LangChain OpenAI for model integration
- OpenAI SDK for API access
- Pydantic for structured data and validation
- python-dotenv for local environment variable loading
- uv for dependency and virtual environment management

## Project Structure

```text
langgraph_planning_agent/
|-- .env                     # Local secrets and model configuration
|-- .gitignore               # Files and folders excluded from Git
|-- .python-version          # Python version used by this project
|-- pyproject.toml           # Package metadata, dependencies, and CLI entry point
|-- README.md                # Project and file documentation
|-- uv.lock                  # Reproducible dependency lock file
`-- src/
    `-- langgraph_planning_agent/
        `-- __init__.py      # Package entry point and main() placeholder
```

## File Guide

| File or folder | Purpose |
| --- | --- |
| [`.env`](.env) | Stores local credentials and settings such as `OPENAI_API_KEY` and `OPENAI_MODEL`. Keep this file private and do not commit API keys. |
| [`.gitignore`](.gitignore) | Excludes Python caches, build products, virtual environments, and local `.env` files from version control. |
| [`.python-version`](.python-version) | Pins the project to Python 3.11. |
| [`pyproject.toml`](pyproject.toml) | Defines project metadata, the Python requirement, dependencies, build backend, and the `langgraph-planning-agent` console command. |
| [`uv.lock`](uv.lock) | Locks resolved dependency versions for consistent installs. |
| [`src/langgraph_planning_agent/__init__.py`](src/langgraph_planning_agent/__init__.py) | Defines the Python package and its `main()` entry point, which currently prints `Hello from langgraph-planning-agent!`. |
| [`.venv/`](.venv) | Local virtual environment created by uv. It should not be committed. |

## Prerequisites

- Python 3.11 or newer
- [uv](https://docs.astral.sh/uv/)
- An OpenAI API key

## Setup

### 1. Create the local environment file

Create or update `.env` in the project root:

```dotenv
OPENAI_API_KEY=your-openai-api-key
OPENAI_MODEL=gpt-4o
```

Never commit real API keys. Use a separate key for development and revoke any key
that is exposed.

### 2. Install dependencies

```powershell
uv sync
```

## Run the Project

After installation, run the console script:

```powershell
uv run langgraph-planning-agent
```

Alternatively, call the package entry point directly:

```powershell
uv run python -c "from langgraph_planning_agent import main; main()"
```

Expected placeholder output:

```text
Hello from langgraph-planning-agent!
```

## Development

Add planning nodes and graph state models under
[`src/langgraph_planning_agent/`](src/langgraph_planning_agent). The package entry
point should remain responsible for initializing configuration and invoking the
compiled LangGraph workflow.

Before adding implementation code:

1. Define the planning state and expected inputs.
2. Add graph nodes for planning, validation, and optional user feedback.
3. Compile the graph and expose the result through `main()`.
4. Add focused tests for state transitions and final plans.