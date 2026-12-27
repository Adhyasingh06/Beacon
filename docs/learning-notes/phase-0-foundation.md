## Concepts learned

- **Virtual environment:** A private folder (`.venv`) holding the Python packages for one project only. It keeps Beacon's libraries and versions separate from other projects, so they can't conflict. `requirements.txt` records the exact versions so the environment can be rebuilt anywhere, including in CI.

- **FastAPI vs Uvicorn:** FastAPI is the web framework. It maps URLs to Python functions, validates data with Pydantic and generates the `/docs` page. Uvicorn is the server that listens on a port, receives HTTP requests and hands them to FastAPI. FastAPI can't serve requests without a server like Uvicorn.

- **Vite:** The frontend's development server and build tool. In development it serves the React app instantly and reloads it when files change. For production, `vite build` bundles everything into optimized static files in `dist/`.

- **Tailwind CSS:** A utility-first styling approach. Instead of writing separate CSS files, I add small classes like `p-4` or `text-white` directly to elements. Tailwind scans the code and generates only the CSS actually used, which keeps the design consistent and the file small.

- **Docker image vs container:** An image is a read-only package containing a program and everything it needs (for example, `postgres:17`). A container is a running instance of that image. One image can start many containers.

- **Docker volume:** Storage managed by Docker that lives outside the container. Without it, database data would be deleted whenever the container is removed. With it, the data persists across `docker compose down` and restarts. Only `docker compose down -v` deletes it.

- **.gitignore and why .env is excluded:** `.gitignore` tells Git which files never to track. `.env` holds real secrets such as passwords and API keys, and anything pushed to GitHub can be exposed and stays in history even if deleted later. So `.env` is ignored, and `.env.example` (placeholders only) is committed to show which settings are needed. `.venv` and `node_modules` are ignored because they are huge and can be regenerated.

# Technologies introduced
Git, Python 3.14, FastAPI, Uvicorn, Node.js, Vite, React, TypeScript, Tailwind CSS v4, ESLint, Docker, Docker Compose, PostgreSQL 17

## Important files
- backend/app/main.py: the FastAPI app and health endpoint
- frontend/vite.config.ts: Vite configuration, including the Tailwind plugin
- docker-compose.yml: defines the PostgreSQL container
- .env.example: template of required configuration (real .env is never committed)

## Common errors I hit
- PowerShell blocked npm.ps1 (execution policy) -> Set-ExecutionPolicy RemoteSigned for CurrentUser
- python not recognized (Store alias) -> used py instead
- WSL needed Virtual Machine Platform -> enabled it

## Interview questions I should be able to answer
- Why use a virtual environment?
- What does Uvicorn do that FastAPI doesn't?
- What is the difference between an image and a container?
- Why is .env not committed to Git?
