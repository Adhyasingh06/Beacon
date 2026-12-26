# Beacon

> AI-powered news intelligence platform

Beacon helps users monitor, organize and understand news from multiple sources. It collects articles from RSS feeds, analyzes them with a large language model, and presents summaries, sentiment and trends in a personalized dashboard.

This is a student-led, full-stack software engineering project built incrementally with AI assistance. Every feature is tested and documented before the next one starts.

## Status

Beacon is in **Phase 0 (planning and foundation)**. Nothing below is implemented yet unless marked.

| Feature | Status |
|---|---|
| Repository and project structure | Done |
| Backend and database | Planned (Phase 1) |
| Frontend foundation | Planned (Phase 2) |
| Authentication and topic preferences | Planned (Phase 3) |
| RSS news ingestion | Planned (Phase 4) |
| AI summaries, sentiment, key points | Planned (Phase 5) |
| Search, filters, bookmarks | Planned (Phase 6) |
| Analytics and daily briefings | Planned (Phase 7) |
| Testing, CI/CD, deployment | Planned (Phase 8) |

## Planned features

- Aggregate articles from RSS feeds with deduplication
- AI-generated summaries, key points, sentiment and categories
- Keyword, company and industry monitoring
- Search and filtering
- Saved articles
- User-triggered personalized briefings
- Trend analytics from SQL aggregation

## Tech stack

| Layer | Technologies |
|---|---|
| Frontend | React, TypeScript, Vite, Tailwind CSS, React Router, TanStack Query, Axios, Recharts |
| Backend | Python, FastAPI, SQLAlchemy, Pydantic, Alembic |
| Database | PostgreSQL |
| Ingestion | Feedparser, HTTPX, APScheduler |
| AI | One LLM provider (to be chosen in Phase 5) |
| DevOps | Docker, Docker Compose, GitHub Actions, Pytest, Vitest, Ruff, ESLint |

## Repository structure

```
frontend/   React application
backend/    FastAPI application
docs/       Architecture, database, API docs and learning notes
.github/    CI workflows
```

## Getting started

Setup instructions will be added as each phase is completed.

## License

MIT. See [LICENSE](LICENSE).
