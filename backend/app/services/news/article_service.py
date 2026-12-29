from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.models.article import Article


def list_articles(db: Session, limit: int, offset: int) -> tuple[list[Article], int]:
    total = db.scalar(select(func.count()).select_from(Article)) or 0
    stmt = (
        select(Article)
        .order_by(Article.published_at.desc().nulls_last(), Article.id.desc())
        .limit(limit)
        .offset(offset)
    )
    return list(db.scalars(stmt)), total


def get_article(db: Session, article_id: int) -> Article | None:
    return db.get(Article, article_id)
