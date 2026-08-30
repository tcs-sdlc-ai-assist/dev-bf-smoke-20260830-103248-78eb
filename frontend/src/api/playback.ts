import type {
  PlaybackHeartbeatRequest,
  PlaybackHeartbeatResponse,
  PlaybackInitializeRequest,
  PlaybackSession,
} from '../types';

const apiBaseUrl = import.meta.env.VITE_API_URL ?? '';
const demoAccessToken = import.meta.env.VITE_DEMO_ACCESS_TOKEN ?? '';

/** Initialize playback and expose structured API failures as user-facing errors. */
export async function initializePlayback(request: PlaybackInitializeRequest): Promise<PlaybackSession> {
  const response = await fetch(`${apiBaseUrl}/api/v1/playback/session/initialize`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${demoAccessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(request),
  });
  if (!response.ok) {
    const body = await response.json().catch(() => ({ message: 'Playback initialization failed.' }));
    throw new Error(body.message ?? body.detail ?? 'Playback initialization failed.');
  }
  return response.json() as Promise<PlaybackSession>;
}

/** Send a session-bound playback heartbeat to refresh server-side progress. */
export async function heartbeatPlayback(
  request: PlaybackHeartbeatRequest,
): Promise<PlaybackHeartbeatResponse> {
  const response = await fetch(`${apiBaseUrl}/api/v1/playback/session/heartbeat`, {
    method: 'POST',
    headers: {
      Authorization: `Bearer ${demoAccessToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify(request),
  });
  if (!response.ok) {
    const body = await response.json().catch(() => ({ message: 'Playback heartbeat failed.' }));
    throw new Error(body.message ?? body.detail ?? 'Playback heartbeat failed.');
  }
  return response.json() as Promise<PlaybackHeartbeatResponse>;
}