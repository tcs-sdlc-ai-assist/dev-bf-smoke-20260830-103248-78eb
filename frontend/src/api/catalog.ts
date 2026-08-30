import type { CatalogTitle, CatalogTitlePage } from '../types';

const apiBaseUrl = import.meta.env.VITE_API_URL ?? '';

/** Fetch JSON and expose API failures as useful errors. */
async function request<T>(path: string): Promise<T> {
  const response = await fetch(`${apiBaseUrl}${path}`);
  if (!response.ok) {
    const body = await response.json().catch(() => ({ detail: 'Catalog request failed.' }));
    throw new Error(body.detail ?? 'Catalog request failed.');
  }
  return response.json() as Promise<T>;
}

/** Retrieve a bounded page of public catalog titles. */
export function fetchCatalogTitles(limit = 12, offset = 0): Promise<CatalogTitlePage> {
  return request<CatalogTitlePage>(`/api/v1/catalog/titles?limit=${limit}&offset=${offset}`);
}

/** Retrieve a single published title. */
export function fetchCatalogTitle(titleId: string): Promise<CatalogTitle> {
  return request<CatalogTitle>(`/api/v1/catalog/titles/${titleId}`);
}
