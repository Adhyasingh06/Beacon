import { Route, Routes } from 'react-router-dom'
import DashboardPage from './features/dashboard/DashboardPage'
import NewsPage from './features/news/NewsPage'
import NotFoundPage from './features/news/NotFoundPage'
import AppLayout from './layouts/AppLayout'

export default function App() {
  return (
    <Routes>
      <Route element={<AppLayout />}>
        <Route index element={<DashboardPage />} />
        <Route path="news" element={<NewsPage />} />
        <Route path="*" element={<NotFoundPage />} />
      </Route>
    </Routes>
  )
}