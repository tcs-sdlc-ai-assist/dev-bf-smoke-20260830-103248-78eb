import { useState } from 'react';

import type { CatalogTitle, DeviceInfo, PlaybackSession } from '../../types';

interface PlaybackPanelProps {
  title: CatalogTitle;
  profileId: string;
  loading: boolean;
  error: string | null;
  session: PlaybackSession | null;
  onInitialize: (deviceInfo: DeviceInfo) => Promise<void>;
}

/** Render accessible playback device inputs and session initialization state. */
export const PlaybackPanel: React.FC<PlaybackPanelProps> = ({ title, profileId, loading, error, session, onInitialize }) => {
  const [deviceId, setDeviceId] = useState('web-demo-device');
  const [deviceType, setDeviceType] = useState('WEB');
  const [drmSystem, setDrmSystem] = useState('WIDEVINE');
  const [resolution, setResolution] = useState('1080p');
  const [supportsHdr10, setSupportsHdr10] = useState(false);

  const submit = async (event: React.FormEvent<HTMLFormElement>): Promise<void> => {
    event.preventDefault();
    await onInitialize({ device_id: deviceId, device_type: deviceType, drm_system: drmSystem, max_supported_resolution: resolution, supports_hdr10: supportsHdr10 });
  };

  return (
    <section className="playback-panel" aria-labelledby="playback-heading">
      <div>
        <p className="eyebrow">PLAYBACK SETUP</p>
        <h2 id="playback-heading">Prepare {title.name}</h2>
        <p className="playback-panel__copy">Choose this viewer’s device context to request a secure playback session.</p>
      </div>
      <form className="playback-form" onSubmit={submit}>
        <input type="hidden" value={profileId} readOnly />
        <label htmlFor="device-id">Device ID</label>
        <input id="device-id" value={deviceId} onChange={(event) => setDeviceId(event.target.value)} required />
        <label htmlFor="device-type">Device type</label>
        <select id="device-type" value={deviceType} onChange={(event) => setDeviceType(event.target.value)}>
          <option value="WEB">Web</option>
          <option value="SMART_TV">Smart TV</option>
          <option value="MOBILE">Mobile</option>
        </select>
        <label htmlFor="drm-system">DRM system</label>
        <select id="drm-system" value={drmSystem} onChange={(event) => setDrmSystem(event.target.value)}>
          <option value="WIDEVINE">Widevine</option>
          <option value="FAIRPLAY">FairPlay</option>
          <option value="PLAYREADY">PlayReady</option>
        </select>
        <label htmlFor="resolution">Maximum resolution</label>
        <select id="resolution" value={resolution} onChange={(event) => setResolution(event.target.value)}>
          <option value="720p">720p</option>
          <option value="1080p">1080p</option>
          <option value="4K">4K</option>
        </select>
        <label className="checkbox-label" htmlFor="hdr10"><input id="hdr10" type="checkbox" checked={supportsHdr10} onChange={(event) => setSupportsHdr10(event.target.checked)} /> Supports HDR10</label>
        <button type="submit" disabled={loading}>{loading ? 'Initializing…' : 'Initialize playback'}</button>
      </form>
      {error && <p className="playback-alert" role="alert">{error}</p>}
      {session && <div className="playback-session" aria-live="polite"><p className="eyebrow">SESSION READY</p><dl><div><dt>Session ID</dt><dd>{session.session_id}</dd></div><div><dt>Resume time</dt><dd>{session.resume_offset_sec} seconds</dd></div><div><dt>Manifest host</dt><dd>{new URL(session.playback_manifest_url).host}</dd></div></dl></div>}
    </section>
  );
};