import { CatalogRail } from '../components/catalog/CatalogRail';
import { useCatalog } from '../hooks/useCatalog';

/** Present the public catalog home with loading, error, empty, and content states. */
export default function CatalogPage(): JSX.Element {
  const { titles, total, loading, error, retry } = useCatalog();

  return (
    <main>
      <section className="hero" aria-labelledby="page-title">
        <div className="hero__texture" />
        <div className="hero__content">
          <p className="eyebrow">LANTERN PRESENTS</p>
          <h1 id="page-title">Stories that leave a light on.</h1>
          <p className="hero__copy">A quiet place for expansive cinema, sharp series, and the work that stays with you after the credits.</p>
          <a className="hero__link" href="#catalog-heading">Explore the collection <span aria-hidden="true">→</span></a>
        </div>
        <p className="hero__count"><strong>{loading ? '—' : total}</strong> selected titles</p>
      </section>
      <div className="page-shell">
        {loading && (
          <section aria-live="polite" aria-label="Loading catalog">
            <div className="section-heading"><div><p className="eyebrow">LOADING</p><h2>Opening the archive</h2></div></div>
            <div className="catalog-grid" aria-hidden="true">{Array.from({ length: 4 }, (_, index) => <div className="title-card skeleton" key={index} />)}</div>
          </section>
        )}
        {error && (
          <section className="status-panel" role="alert">
            <p className="eyebrow">CATALOG UNAVAILABLE</p><h2>We could not open the collection.</h2><p>{error}</p>
            <button type="button" onClick={retry}>Try again</button>
          </section>
        )}
        {!loading && !error && titles.length === 0 && (
          <section className="status-panel" aria-live="polite"><p className="eyebrow">NOTHING HERE YET</p><h2>The collection is taking a breath.</h2><p>Please return shortly for new selections.</p></section>
        )}
        {!loading && !error && titles.length > 0 && <CatalogRail titles={titles} />}
      </div>
    </main>
  );
}
