# Beacon Architecture

```mermaid
flowchart TD
    A["News Sources (RSS / API)"] --> B["News Ingestion Service"]
    B --> C["Article Processing and Deduplication"]
    C --> D[("PostgreSQL")]
    D --> E["AI Analysis Service"]
    E --> D
    D --> F["FastAPI REST Backend"]
    F --> G["React Frontend"]
    G --> H["User Dashboard"]
```

## Layers

- **Ingestion:** scheduled job fetches RSS feeds, normalizes and deduplicates articles.
- **Storage:** PostgreSQL holds all application data. Alembic manages schema changes.
- **Intelligence:** an isolated AI service generates summaries, sentiment and key points, and stores them.
- **API:** FastAPI exposes REST endpoints under `/api/v1/`.
- **UI:** React calls the API through Axios and TanStack Query.

## Backend request flow

Route (HTTP) -> Service (business logic) -> Database layer (persistence)

## Status

Implemented: FastAPI health endpoint, Vite + React + Tailwind scaffold, PostgreSQL via Docker Compose.
Planned: everything else.
