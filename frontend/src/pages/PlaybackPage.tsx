import { Link, useParams } from 'react-router-dom';

import { HeartbeatControls } from '../components/playback/HeartbeatControls';
import { PlaybackPanel } from '../components/playback/PlaybackPanel';
import { useCatalog } from '../hooks/useCatalog';
import { usePlaybackSession } from '../hooks/usePlaybackSession';

const demoProfileId = import.meta.env.VITE_DEMO_ADULT_PROFILE_ID ?? '';

/** Present title metadata and the playback initialization workflow. */
export default function PlaybackPage(): JSX.Element {
  const { titleId } = useParams<{ titleId: string }>();
  const { session, loading: sessionLoading, error: sessionError, initialize } = usePlaybackSession();
  const { titles, loading, error } = useCatalog();
  const title = titles.find((item) => item.title_id === titleId);

  if (error) return <main className="page-shell"><section className="status-panel" role="alert"><h1>Title unavailable</h1><p>{error}</p><Link to="/">Return to collection</Link></section></main>;
  if (loading || !title) return <main className="page-shell"><section className="status-panel" aria-live="polite"><p>Loading title…</p></section></main>;

  return (
    <main className="playback-page">
      <img className="playback-page__image" src={title.poster_landscape_url} alt={`${title.name} landscape`} />
      <div className="playback-page__content">
        <p className="eyebrow">{title.content_type} · {title.release_year}</p>
        <h1>{title.name}</h1>
        <p className="playback-page__synopsis">{title.synopsis}</p>
        <p className="detail-page__meta">{title.maturity_rating} · {title.genres.join(' / ')}</p>
        <PlaybackPanel
          title={title}
          profileId={demoProfileId}
          loading={sessionLoading}
          error={sessionError}
          session={session}
          onInitialize={(deviceInfo) => initialize({
            profile_id: demoProfileId,
            content_id: title.title_id,
            device_info: deviceInfo,
          })}
        />
        {session && (
          <HeartbeatControls
            session={session}
            profileId={demoProfileId}
            contentId={title.title_id}
          />
        )}
        <Link className="back-link" to="/">Return to collection</Link>
      </div>
    </main>
  );
}