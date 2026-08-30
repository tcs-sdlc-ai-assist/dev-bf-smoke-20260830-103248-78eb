import { render, screen } from '@testing-library/react';
import { BrowserRouter } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';

import CatalogPage from './CatalogPage';

const title = { title_id: 'title-1', content_type: 'MOVIE' as const, name: 'Tide Country', synopsis: 'A coastal story.', release_year: 2024, maturity_rating: 'PG-13', poster_portrait_url: 'https://example.com/tide.jpg', poster_landscape_url: 'https://example.com/tide-landscape.jpg', trailer_manifest_url: null, genres: ['Drama'], cast_members: ['Mara Iqbal'], directors: ['Elena Price'] };

afterEach(() => vi.restoreAllMocks());

describe('CatalogPage', () => {
  it('renders titles returned by the HTTP boundary as semantic links', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ items: [title], total: 1 }), { status: 200 }));
    render(<BrowserRouter><CatalogPage /></BrowserRouter>);
    expect(await screen.findByRole('link', { name: 'View Tide Country' })).toHaveAttribute('href', '/titles/title-1');
    expect(screen.getByAltText('Tide Country poster')).toBeInTheDocument();
  });

  it('renders a recoverable error when the HTTP request fails', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ detail: 'Offline' }), { status: 503 }));
    render(<BrowserRouter><CatalogPage /></BrowserRouter>);
    expect(await screen.findByRole('alert')).toHaveTextContent('Offline');
    expect(screen.getByRole('button', { name: 'Try again' })).toBeInTheDocument();
  });

  it('shows the archive loading status before a catalog response resolves', () => {
    vi.spyOn(globalThis, 'fetch').mockReturnValue(new Promise(() => {}) as Promise<Response>);
    render(<BrowserRouter><CatalogPage /></BrowserRouter>);
    expect(screen.getByText('Opening the archive')).toBeInTheDocument();
  });

  it('renders an intentional empty collection state', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ items: [], total: 0 }), { status: 200 }));
    render(<BrowserRouter><CatalogPage /></BrowserRouter>);
    expect(await screen.findByText('The collection is taking a breath.')).toBeInTheDocument();
    expect(screen.queryByRole('link', { name: /View / })).not.toBeInTheDocument();
  });
});
