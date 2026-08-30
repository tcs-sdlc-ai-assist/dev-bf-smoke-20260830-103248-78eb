import { useCallback, useState } from 'react';

import { initializePlayback } from '../api/playback';
import type { PlaybackInitializeRequest, PlaybackSession } from '../types';

interface UsePlaybackSessionResult {
  session: PlaybackSession | null;
  loading: boolean;
  error: string | null;
  initialize: (request: PlaybackInitializeRequest) => Promise<void>;
}

/** Initialize a playback session and represent loading, result, and failure states. */
export function usePlaybackSession(): UsePlaybackSessionResult {
  const [session, setSession] = useState<PlaybackSession | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const initialize = useCallback(async (request: PlaybackInitializeRequest) => {
    setLoading(true);
    setError(null);
    try {
      setSession(await initializePlayback(request));
    } catch (reason: unknown) {
      setSession(null);
      setError(reason instanceof Error ? reason.message : 'Playback initialization failed.');
    } finally {
      setLoading(false);
    }
  }, []);

  return { session, loading, error, initialize };
}