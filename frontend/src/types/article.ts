export interface Article {
  id: number
  title: string
  description: string | null
  source_name: string
  source_url: string
  canonical_url: string
  image_url: string | null
  published_at: string | null
  collected_at: string
}

export interface ArticleList {
  items: Article[]
  total: number
  limit: number
  offset: number
}
