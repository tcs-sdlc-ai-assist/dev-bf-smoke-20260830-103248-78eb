import React from 'react';
import { Link, useParams } from 'react-router-dom';

import { fetchCatalogTitle } from './api/catalog';
import CatalogPage from './pages/CatalogPage';

/** Display a lightweight detail view built from the catalog detail endpoint. */
const TitleDetailPage: React.FC = () => {
  const { titleId } = useParams<{ titleId: string }>();
  const [title, setTitle] = React.useState<Awaited<ReturnType<typeof fetchCatalogTitle>> | null>(null);
  const [error, setError] = React.useState<string | null>(null);

  React.useEffect(() => {
    if (!titleId) return;
    fetchCatalogTitle(titleId).then(setTitle).catch((reason: unknown) => setError(reason instanceof Error ? reason.message : 'Unable to load title.'));
  }, [titleId]);

  if (error) return <main className="page-shell"><section className="status-panel" role="alert"><h1>Title unavailable</h1><p>{error}</p><Link to="/">Return to collection</Link></section></main>;
  if (!title) return <main className="page-shell"><section className="status-panel" aria-live="polite"><p>Loading title…</p></section></main>;

  return <main className="detail-page"><img src={title.poster_landscape_url} alt={`${title.name} landscape`} /><div className="detail-page__content"><p className="eyebrow">{title.content_type} · {title.release_year}</p><h1>{title.name}</h1><p>{title.synopsis}</p><p className="detail-page__meta">{title.maturity_rating} · {title.genres.join(' / ')}</p><Link to="/">Return to collection</Link></div></main>;
};

/** Define public catalog routes. */
export const routes = [
  { path: '/', element: <CatalogPage /> },
  { path: '/titles/:titleId', element: <TitleDetailPage /> },
];
