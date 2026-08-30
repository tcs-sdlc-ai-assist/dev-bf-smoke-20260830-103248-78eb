import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import { afterEach, describe, expect, it, vi } from 'vitest';

import { HeartbeatControls } from '../components/playback/HeartbeatControls';

const session = {
  session_id: 'session-1',
  playback_manifest_url: 'https://media.example/manifest.mpd',
  drm_license_server_url: 'https://drm.example/license',
  resume_offset_sec: 42,
  intro_markers: { skip_available: false, start_sec: null, end_sec: null },
  credits_marker: { start_sec: 3120 },
  heartbeat_interval_sec: 5,
};

afterEach(() => vi.restoreAllMocks());

describe('HeartbeatControls', () => {
  it('submits session-scoped telemetry and shows an ACK status', async () => {
    const user = userEvent.setup();
    const fetchSpy = vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ status: 'ACK', terminate_stream: false }), { status: 200 }));
    render(<HeartbeatControls session={session} profileId="profile-1" contentId="content-1" />);
    await user.clear(screen.getByLabelText('Position (seconds)'));
    await user.type(screen.getByLabelText('Position (seconds)'), '77');
    await user.click(screen.getByRole('button', { name: 'Send heartbeat' }));
    expect(await screen.findByRole('status')).toHaveTextContent('Heartbeat ACK received.');
    expect(fetchSpy).toHaveBeenCalledWith('/api/v1/playback/session/heartbeat', expect.objectContaining({
      method: 'POST',
      body: JSON.stringify({ session_id: 'session-1', profile_id: 'profile-1', content_id: 'content-1', current_position_sec: 77, buffered_duration_sec: 8, current_bitrate_kbps: 2500, dropped_frames_delta: 0, rebuffer_events_delta: 0 }),
    }));
  });

  it('shows an alert when the heartbeat API returns a structured failure', async () => {
    const user = userEvent.setup();
    vi.spyOn(globalThis, 'fetch').mockResolvedValue(new Response(JSON.stringify({ error: 'SESSION_NOT_FOUND', message: 'Playback session was not found or has expired.' }), { status: 404 }));
    render(<HeartbeatControls session={session} profileId="profile-1" contentId="content-1" />);
    await user.click(screen.getByRole('button', { name: 'Send heartbeat' }));
    expect(await screen.findByRole('alert')).toHaveTextContent('Playback session was not found or has expired.');
  });
});
