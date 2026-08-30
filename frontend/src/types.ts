export type ContentType = 'MOVIE' | 'SERIES';

export interface CatalogTitle {
  title_id: string;
  content_type: ContentType;
  name: string;
  synopsis: string;
  release_year: number;
  maturity_rating: string;
  poster_portrait_url: string;
  poster_landscape_url: string;
  trailer_manifest_url: string | null;
  genres: string[];
  cast_members: string[];
  directors: string[];
}

export interface CatalogTitlePage {
  items: CatalogTitle[];
  total: number;
}

export interface DeviceInfo {
  device_id: string;
  device_type: string;
  drm_system: string;
  max_supported_resolution: string;
  supports_hdr10: boolean;
}

export interface PlaybackInitializeRequest {
  profile_id: string;
  content_id: string;
  device_info: DeviceInfo;
}

export interface PlaybackSession {
  session_id: string;
  playback_manifest_url: string;
  drm_license_server_url: string;
  resume_offset_sec: number;
  intro_markers: { skip_available: boolean; start_sec: number | null; end_sec: number | null };
  credits_marker: { start_sec: number };
  heartbeat_interval_sec: number;
}

export interface PlaybackHeartbeatRequest {
  session_id: string;
  profile_id: string;
  content_id: string;
  current_position_sec: number;
  buffered_duration_sec: number;
  current_bitrate_kbps: number;
  dropped_frames_delta: number;
  rebuffer_events_delta: number;
}

export interface PlaybackHeartbeatResponse {
  status: 'ACK';
  terminate_stream: boolean;
}
