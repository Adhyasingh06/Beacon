import { useQuery } from '@tanstack/react-query'
import { fetchArticles } from '../../services/articles'

export function useArticles(limit = 20, offset = 0) {
  return useQuery({
    queryKey: ['articles', limit, offset],
    queryFn: () => fetchArticles(limit, offset),
  })
}