import { useCallback, useEffect, useState } from 'react';

import { fetchCatalogTitles } from '../api/catalog';
import type { CatalogTitle } from '../types';

interface UseCatalogResult {
  titles: CatalogTitle[];
  total: number;
  loading: boolean;
  error: string | null;
  retry: () => void;
}

/** Load public catalog titles and represent each asynchronous state. */
export function useCatalog(limit = 12): UseCatalogResult {
  const [titles, setTitles] = useState<CatalogTitle[]>([]);
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [attempt, setAttempt] = useState(0);

  const retry = useCallback(() => setAttempt((current) => current + 1), []);

  useEffect(() => {
    let active = true;
    setLoading(true);
    setError(null);

    fetchCatalogTitles(limit)
      .then((page) => {
        if (active) {
          setTitles(page.items);
          setTotal(page.total);
        }
      })
      .catch((reason: unknown) => {
        if (active) {
          setError(reason instanceof Error ? reason.message : 'Unable to load the catalog.');
        }
      })
      .finally(() => {
        if (active) {
          setLoading(false);
        }
      });

    return () => {
      active = false;
    };
  }, [attempt, limit]);

  return { titles, total, loading, error, retry };
}
