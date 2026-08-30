import { Link } from 'react-router-dom';

import type { CatalogTitle } from '../../types';

interface TitleCardProps {
  title: CatalogTitle;
}

/** Render a semantic, image-led link to a catalog title. */
export const TitleCard: React.FC<TitleCardProps> = ({ title }) => (
  <article className="title-card">
    <Link className="title-card__link" to={`/titles/${title.title_id}`} aria-label={`View ${title.name}`}>
      <img className="title-card__image" src={title.poster_portrait_url} alt={`${title.name} poster`} />
      <div className="title-card__scrim" />
      <div className="title-card__content">
        <p className="title-card__eyebrow">{title.content_type} · {title.release_year}</p>
        <h3>{title.name}</h3>
        <p className="title-card__meta">{title.maturity_rating} · {title.genres.slice(0, 2).join(' / ')}</p>
      </div>
    </Link>
  </article>
);
