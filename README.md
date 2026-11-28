# backend_example

> **Status: work in progress / early.** Minimal FastAPI starter. Not production-ready.

Small, relaxed Python backend built with [FastAPI](https://fastapi.tiangolo.com/).
It currently exposes a single `GET /` endpoint and serves auto-generated API docs.

## What it does

- FastAPI app in [`main.py`](main.py).
- `GET /` → `{"message": "Hello FastAPI!"}`.
- Interactive API docs (Swagger UI): `GET /docs`.
- ReDoc: `GET /redoc`.
- OpenAPI schema: `GET /openapi.json`.
- Runs on plain Python or in Docker / Docker Compose.
- No configuration or secrets required to run locally.

## Requirements

- **Python 3.13+** (this project uses 3.13 in Docker; 3.12 likely also fine). Local venvs in other versions may work.
- Optional: **Docker** + **Docker Compose** for the containerized workflow.
- See [`requirements.txt`](requirements.txt). Versions are currently **not pinned**; for reproducible installs, pin them (e.g. `pip freeze > requirements.txt`) or use a lockfile.

## Quick start — plain Python

```shell
# clone / copy this repository, then:
python -m venv .venv

# activate the venv
source .venv/bin/activate          # Linux / macOS
# .venv\Scripts\activate           # Windows (PowerShell: .venv\Scripts\Activate.ps1)

python -m pip install --upgrade pip
python -m pip install -r requirements.txt

python -m uvicorn main:app --host 127.0.0.1 --port 8000 --reload
```

Open:

- App: <http://127.0.0.1:8000/>
- Swagger docs: <http://127.0.0.1:8000/docs>
- ReDoc: <http://127.0.0.1:8000/redoc>
- OpenAPI JSON: <http://127.0.0.1:8000/openapi.json>

## Quick start — Docker

### Docker Compose (dev)

```shell
docker compose up --build
```

Then open <http://localhost:8000/> and <http://localhost:8000/docs>.

> Compose file is **dev-oriented**: `--reload`, mounts `.` → `/app`. Use a separate production setup later.
> Careful: mounting `.` also mounts a host `.venv` into `/app/.venv`; the container uses its own Python. (Can be ignored or excluded with an anonymous volume `- /app/.venv`.)

### Plain Docker

```shell
docker build -t backend_example .
docker run -p 8000:8000 backend_example
```

Then open <http://localhost:8000/> and <http://localhost:8000/docs>.

## API

| Method | Path | Description |
| --- | --- | --- |
| `GET` | `/` | Returns `{"message": "Hello FastAPI!"}` |
| `GET` | `/docs` | Swagger UI (`docs_url="/docs"`) |
| `GET` | `/redoc` | ReDoc (`redoc_url="/redoc"`) |
| `GET` | `/openapi.json` | OpenAPI schema (`openapi_url="/openapi.json"`) |

More endpoints will be added as the project grows.

## Project layout

```text
.
├── main.py               # FastAPI application
├── requirements.txt      # Python dependencies (currently unpinned)
├── Dockerfile            # python:3.13-slim image
├── docker-compose.yaml   # local dev compose
├── .dockerignore
├── .gitignore
├── README.md
├── CHANGELOG.md          # changelog (Keep a Changelog style; automation scaffolded)
├── .github/
│   └── workflows/
│       └── release-please.yml   # automatic changelog + release (needs GitHub)
├── release-please-config.json
├── .release-please-manifest.json
└── .venv/                # local virtualenv, NOT committed
```

## Configuration

No environment variables are required to run locally. `.env` is git-ignored.
**Do not commit secrets.** When adding Kaggle (`kaggle.json`), Hugging Face (`HF_TOKEN`),
database URLs, or a Kotlin-frontend CORS setup, keep secrets in `.env`/CI secrets, not in Git.

> **CORS:** not configured yet. For a separate frontend (e.g. Kotlin), add `CORSMiddleware`
> with explicit allowed origins when wiring it up.

## Contributing / commits

- Use **[Conventional Commits](https://www.conventionalcommits.org/)**: `feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`; `!` or `BREAKING CHANGE:` for breaking changes.
- Don't commit `.venv`, `.idea`, `__pycache__`, `*.pyc`, `.env`, local data, or build outputs.
- Keep `main.py` version and `CHANGELOG` version in sync (currently app `0.0.1` vs changelog `0.1.0` — see note below).

## Changelog

See [`CHANGELOG.md`](CHANGELOG.md). Format follows **[Keep a Changelog](https://keepachangelog.com/)** + **[Semantic Versioning](https://semver.org/)**.

**Automatic changelog (scaffolded):** [release-please](https://github.com/googleapis/release-please)
via `.github/workflows/release-please.yml`. Requires a **GitHub** repo + `main` branch + Conventional Commits.
On push to `main` it opens/updates a Release PR (updates `CHANGELOG.md` + version), then creates a `vX.Y.Z` tag + GitHub Release on merge.

> Note: `release-type: simple` does **not** rewrite `version="0.0.1"` in `main.py`.
> Sync it manually, or later read version from package metadata / `__version__`.
> This automation is **not** yet connected to any binary/release build; that's a separate workflow.


## License

No `LICENSE` file yet. Until one is added, default copyright applies.
