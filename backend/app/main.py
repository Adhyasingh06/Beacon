from fastapi import Depends, FastAPI, HTTPException, status
from sqlalchemy.orm import Session

from app.database.session import get_db
from app.services.health import database_is_reachable

app = FastAPI(title="Beacon API", version="0.1.0")


@app.get("/api/v1/health")
def health_check(db: Session = Depends(get_db)) -> dict[str, str]:
    if not database_is_reachable(db):
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Database unavailable",
        )
    return {"status": "ok", "database": "ok"}
