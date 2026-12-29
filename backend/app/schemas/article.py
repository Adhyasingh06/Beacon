from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ArticleRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    title: str
    description: str | None
    source_name: str
    source_url: str
    canonical_url: str
    image_url: str | None
    published_at: datetime | None
    collected_at: datetime


class ArticleList(BaseModel):
    items: list[ArticleRead]
    total: int
    limit: int
    offset: int
