# MedSentra — Development Guide

## 1. Development Environment

MedSentra is currently being developed using the following environment:

| Tool | Purpose |
|---|---|
| Python 3.12.16 | Application development |
| uv | Python and dependency management |
| Git | Version control |
| GitHub | Repository and collaboration |
| GitHub Desktop | Branch and commit management |
| FastAPI | Initial backend API framework |
| Pytest | Automated testing |
| Ruff | Linting and code formatting |
| Mypy | Static type checking |

Additional technologies will be introduced as the architecture and requirements evolve.

## 2. Prerequisites

Install the following before setting up the project:

- Python 3.12.16 (managed through uv).
- uv.
- Git.
- GitHub Desktop.
- A code editor such as VS Code or PyCharm.

## 3. Project Setup

### Step 1: Clone the Repository

Clone the MedSentra repository using GitHub Desktop.

Open the repository folder in PowerShell.

### Step 2: Install Dependencies

Run:

```powershell
uv sync
```

This creates or updates the virtual environment and installs the dependencies declared in the project configuration.

### Step 3: Start the Application

Run:

```powershell
uv run uvicorn app.main:app --reload
```

The development server should start locally.

Open the following URLs:

- API health check: `http://127.0.0.1:8000/health`
- API documentation: `http://127.0.0.1:8000/docs`

The health endpoint currently provides a basic application availability check.

## 4. Running Quality Checks

Run these commands before committing changes.

### Automated Tests

```powershell
uv run pytest -v
```

### Code Linting

```powershell
uv run ruff check .
```

### Formatting Check

```powershell
uv run ruff format --check .
```

To automatically format files:

```powershell
uv run ruff format .
```

### Static Type Checking

```powershell
uv run mypy app
```

Resolve relevant errors before submitting changes.

## 5. Project Structure

The project is organized by responsibility.

| Directory | Responsibility |
|---|---|
| `app/` | Main application and API functionality |
| `app/api/` | API routes and request handling |
| `app/core/` | Shared application configuration and core utilities |
| `app/models/` | Data models |
| `app/schemas/` | Request and response schemas |
| `app/services/` | Application and business logic |
| `app/integrations/` | External service integrations |
| `app/agents/` | Agentic workflow components |
| `ai_engine/` | AI processing, retrieval, and evaluation |
| `data/` | Project data organized by processing stage |
| `docs/` | Project documentation |
| `experiments/` | Model experiments and technical evaluations |
| `tests/` | Automated tests |
| `scripts/` | Development and maintenance scripts |
| `.github/workflows/` | GitHub automation and CI workflows |

The structure may evolve as the implementation grows.

## 6. Development Workflow

Development should follow a consistent workflow:

1. Understand the requirement before implementing it.
2. Create a dedicated branch for the task.
3. Implement the functionality in the appropriate module.
4. Add or update relevant tests.
5. Run linting, formatting, type checks, and tests.
6. Review the changes.
7. Commit and push the branch using GitHub Desktop.
8. Open a Pull Request for review.
9. Merge the changes after review.

Use descriptive branch names and commit messages.

Examples:

- Branch: `feature/report-ingestion`
- Branch: `fix/extraction-validation`
- Commit: `feat: add adverse event report ingestion`

## 7. Testing Practices

Testing should be included throughout development rather than postponed until the end.

- Write unit tests for individual functions and components.
- Add integration tests for interactions between modules and external services.
- Add end-to-end tests for important user workflows.
- Test invalid inputs, missing information, and failure scenarios.
- Test access permissions and security-sensitive functionality.
- Maintain separate evaluation datasets for AI capabilities.

AI-generated outputs must be evaluated for accuracy, reliability, source grounding, and uncertainty handling.

## 8. Configuration and Sensitive Information

Application configuration should be managed through environment variables.

- Keep local secrets in an untracked `.env` file.
- Maintain `.env.example` with the required variable names and safe placeholder values.
- Never commit API keys, credentials, private keys, or access tokens.
- Do not commit real patient information or confidential safety reports.
- Use synthetic or appropriately de-identified datasets for development and testing.

## 9. Contribution Guidelines

When adding a new feature:

- Keep responsibilities separated across modules.
- Avoid unnecessary coupling between application and AI components.
- Validate inputs and handle errors explicitly.
- Add tests for new behaviour.
- Preserve source references and data provenance where applicable.
- Document important technical decisions.
- Avoid introducing dependencies without a clear requirement.

The objective is to keep MedSentra understandable, testable, maintainable, and suitable for incremental development.