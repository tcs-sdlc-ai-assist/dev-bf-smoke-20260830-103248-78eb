import { useState } from 'react';

import { heartbeatPlayback } from '../../api/playback';
import type { PlaybackSession } from '../../types';

interface HeartbeatControlsProps {
  session: PlaybackSession | null;
  profileId: string;
  contentId: string;
}

/** Render user-driven telemetry controls for a successfully initialized session. */
export const HeartbeatControls: React.FC<HeartbeatControlsProps> = ({ session, profileId, contentId }) => {
  const [position, setPosition] = useState(session?.resume_offset_sec ?? 0);
  const [buffer, setBuffer] = useState(8);
  const [bitrate, setBitrate] = useState(2500);
  const [pending, setPending] = useState(false);
  const [acknowledged, setAcknowledged] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const submit = async (event: React.FormEvent<HTMLFormElement>): Promise<void> => {
    event.preventDefault();
    if (!session) return;
    setPending(true);
    setAcknowledged(false);
    setError(null);
    try {
      const response = await heartbeatPlayback({
        session_id: session.session_id,
        profile_id: profileId,
        content_id: contentId,
        current_position_sec: position,
        buffered_duration_sec: buffer,
        current_bitrate_kbps: bitrate,
        dropped_frames_delta: 0,
        rebuffer_events_delta: 0,
      });
      setAcknowledged(response.status === 'ACK' && !response.terminate_stream);
    } catch (reason: unknown) {
      setError(reason instanceof Error ? reason.message : 'Playback heartbeat failed.');
    } finally {
      setPending(false);
    }
  };

  return (
    <section className="heartbeat-controls" aria-labelledby="heartbeat-heading">
      <div>
        <p className="eyebrow">PLAYBACK TELEMETRY</p>
        <h2 id="heartbeat-heading">Send a progress update</h2>
        <p className="playback-panel__copy">Submit this viewer’s current signal without starting background telemetry.</p>
      </div>
      <form className="heartbeat-form" onSubmit={submit}>
        <label htmlFor="heartbeat-position">Position (seconds)</label>
        <input id="heartbeat-position" type="number" min="0" step="1" value={position} onChange={(event) => setPosition(Number(event.target.value))} required />
        <label htmlFor="heartbeat-buffer">Buffer (seconds)</label>
        <input id="heartbeat-buffer" type="number" min="0" step="0.1" value={buffer} onChange={(event) => setBuffer(Number(event.target.value))} required />
        <label htmlFor="heartbeat-bitrate">Bitrate (kbps)</label>
        <input id="heartbeat-bitrate" type="number" min="0" step="1" value={bitrate} onChange={(event) => setBitrate(Number(event.target.value))} required />
        <button type="submit" disabled={!session || pending}>{pending ? 'Sending…' : 'Send heartbeat'}</button>
      </form>
      {acknowledged && <p className="heartbeat-status" role="status">Heartbeat ACK received.</p>}
      {error && <p className="playback-alert" role="alert">{error}</p>}
    </section>
  );
};
