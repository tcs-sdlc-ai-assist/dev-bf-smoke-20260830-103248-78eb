import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { BrowserRouter, Routes, Route } from 'react-router-dom';
import { afterEach, describe, expect, it, vi } from 'vitest';

import PlaybackPage from './PlaybackPage';

const title = { title_id: 'title-1', content_type: 'MOVIE' as const, name: 'Tide Country', synopsis: 'A coastal story.', release_year: 2024, maturity_rating: 'PG-13', poster_portrait_url: 'https://example.com/tide.jpg', poster_landscape_url: 'https://example.com/tide-landscape.jpg', trailer_manifest_url: null, genres: ['Drama'], cast_members: ['Mara Iqbal'], directors: ['Elena Price'] };

function renderPage(): void {
  render(<BrowserRouter><Routes><Route path="/titles/:titleId" element={<PlaybackPage />} /></Routes></BrowserRouter>, { wrapper: ({ children }) => <BrowserRouter>{children}</BrowserRouter> });
}

afterEach(() => vi.restoreAllMocks());

describe('PlaybackPage', () => {
  it('renders the returned playback session after initialization', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(new Response(JSON.stringify({ items: [title], total: 1 }), { status: 200 })).mockResolvedValueOnce(new Response(JSON.stringify({ session_id: 'session-1', playback_manifest_url: 'https://media.example/manifest.mpd?token=opaque', drm_license_server_url: 'https://drm.example/v1/widevine/license', resume_offset_sec: 42, intro_markers: { skip_available: false, start_sec: null, end_sec: null }, credits_marker: { start_sec: 3120 }, heartbeat_interval_sec: 5 }), { status: 200 }));
    window.history.pushState({}, '', '/titles/title-1');
    render(<BrowserRouter><Routes><Route path="/titles/:titleId" element={<PlaybackPage />} /></Routes></BrowserRouter>);
    await userEvent.click(await screen.findByRole('button', { name: 'Initialize playback' }));
    expect(await screen.findByText('session-1')).toBeInTheDocument();
    expect(screen.getByText('42 seconds')).toBeInTheDocument();
    expect(screen.getByText('media.example')).toBeInTheDocument();
  });

  it('renders the exact API failure message in an alert', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValueOnce(new Response(JSON.stringify({ items: [title], total: 1 }), { status: 200 })).mockResolvedValueOnce(new Response(JSON.stringify({ error: 'MATURITY_RESTRICTED', message: 'Profile PIN required for TV-MA content.' }), { status: 403 }));
    window.history.pushState({}, '', '/titles/title-1');
    render(<BrowserRouter><Routes><Route path="/titles/:titleId" element={<PlaybackPage />} /></Routes></BrowserRouter>);
    await userEvent.click(await screen.findByRole('button', { name: 'Initialize playback' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Profile PIN required for TV-MA content.');
  });

  it('shows a title loading status while the catalog request is pending', () => {
    vi.spyOn(globalThis, 'fetch').mockReturnValue(new Promise(() => {}) as Promise<Response>);
    window.history.pushState({}, '', '/titles/title-1');
    render(<BrowserRouter><Routes><Route path="/titles/:titleId" element={<PlaybackPage />} /></Routes></BrowserRouter>);
    expect(screen.getByText('Loading title…')).toBeInTheDocument();
  });

  it('renders a recoverable title-unavailable error when catalog loading fails', async () => {
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ detail: 'Catalog unavailable' }), { status: 503 }));
    window.history.pushState({}, '', '/titles/title-1');
    render(<BrowserRouter><Routes><Route path="/titles/:titleId" element={<PlaybackPage />} /></Routes></BrowserRouter>);
    expect(await screen.findByRole('alert')).toHaveTextContent('Catalog unavailable');
    expect(screen.getByRole('link', { name: 'Return to collection' })).toBeInTheDocument();
  });
});