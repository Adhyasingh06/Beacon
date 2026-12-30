import type { ArticleList } from '../types/article'
import { api } from './api'

export async function fetchArticles(
  limit = 20,
  offset = 0,
): Promise<ArticleList> {
  const response = await api.get<ArticleList>('/api/v1/articles', {
    params: { limit, offset },
  })
  return response.data
}