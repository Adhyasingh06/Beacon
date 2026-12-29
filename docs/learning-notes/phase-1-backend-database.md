# Phase 1: Backend and Database

## Concepts learned

- **ORM (SQLAlchemy):** Maps Python classes to database tables, so I write `Article` objects instead of raw SQL. The engine manages a pool of connections, and a session is a short-lived conversation with the database.
- **Primary key, foreign key, constraint, index:** A primary key uniquely identifies a row. A foreign key points to another table's primary key and is enforced by the database. Constraints (unique, not null) enforce rules, and indexes make lookups fast.
- **ON DELETE CASCADE:** Deleting a parent row (a user) automatically deletes dependent child rows (their bookmarks), so no orphan rows remain.
- **Composite unique constraint:** `(user_id, article_id)` on bookmarks means a user can bookmark an article only once, enforced by the database.
- **Migrations (Alembic):** Versioned scripts that change the schema. `upgrade()` applies a change and `downgrade()` undoes it. The `alembic_version` table records which revision is applied. Autogenerate compares the models to the database, and I must read the generated file before applying it.
- **Settings from environment (pydantic-settings):** The database URL comes from `.env`, never from code.
- **Dependency injection (`Depends(get_db)`):** FastAPI creates a session per request and closes it afterwards. Tests can swap it for a fake.
- **Layering:** route (HTTP) -> service (queries and logic) -> models. Schemas (Pydantic) define the JSON shape separately from the database model.
- **Pagination:** `limit` and `offset` with validation (`ge`, `le`), so bad values return 422.
- **Health check with 503:** Monitors read status codes, so a database failure must return 503, not 200.
- **Testing:** Unit tests with a fake dependency (fast, no Docker) and database tests wrapped in a rolled-back transaction (repeatable). Ruff lints and formats; dev tools live in `requirements-dev.txt`.

## Technologies introduced
SQLAlchemy 2.1, psycopg 3, Alembic, pydantic-settings, Pytest, Ruff, httpx

## Important files
- backend/app/core/config.py: settings loaded from .env
- backend/app/database/session.py: engine, session factory, get_db
- backend/app/models/: the seven table definitions
- backend/alembic/versions/: the initial migration
- backend/app/api/v1/articles.py: article routes
- backend/app/services/news/article_service.py: article queries
- backend/tests/: health and article tests

## Common errors I hit
- `pip` "from versions: none" -> transient network failure; retrying worked
- Postgres password authentication failed -> the password is fixed when the volume is first created; recreated the volume
- `alembic init` refused a non-empty folder -> removed `.gitkeep`
- `code backend/...` from inside backend/ opened blank files in the wrong folder -> use paths relative to the current folder
- Ruff B008 on `Depends` -> false positive for FastAPI, configured an exception

## Interview questions I should be able to answer
- What is an ORM and why use one?
- What does ON DELETE CASCADE do?
- What is a migration and why not edit tables by hand?
- Why does the health endpoint return 503?
- Why replace get_db with a fake in tests?
- Why separate schemas from models?