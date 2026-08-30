import type { CatalogTitle } from '../../types';
import { TitleCard } from './TitleCard';

interface CatalogRailProps {
  titles: CatalogTitle[];
}

/** Render a responsive rail of title discovery cards. */
export const CatalogRail: React.FC<CatalogRailProps> = ({ titles }) => (
  <section className="catalog-rail" aria-labelledby="catalog-heading">
    <div className="section-heading">
      <div>
        <p className="eyebrow">CURATED FOR THE NIGHT</p>
        <h2 id="catalog-heading">Now showing</h2>
      </div>
      <p className="section-note">A selective collection of stories with room to linger.</p>
    </div>
    <div className="catalog-grid">
      {titles.map((title) => <TitleCard key={title.title_id} title={title} />)}
    </div>
  </section>
);
