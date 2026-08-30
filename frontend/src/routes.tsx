import CatalogPage from './pages/CatalogPage';
import PlaybackPage from './pages/PlaybackPage';

/** Define public catalog and playback routes. */
export const routes = [
  { path: '/', element: <CatalogPage /> },
  { path: '/titles/:titleId', element: <PlaybackPage /> },
];
