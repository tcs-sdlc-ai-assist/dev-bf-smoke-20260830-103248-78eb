import { BrowserRouter, Link, useRoutes } from 'react-router-dom';

import { routes } from './routes';

/** Render the catalog shell and client-side routes. */
function RoutedApp(): JSX.Element {
  return (
    <>
      <header className="site-header">
        <Link className="wordmark" to="/" aria-label="Lantern catalog home"><span>L</span>ANTERN</Link>
        <p className="site-header__note">A considered streaming collection</p>
      </header>
      {useRoutes(routes)}
      <footer className="site-footer">Lantern · Independent stories, carefully gathered.</footer>
    </>
  );
}

/** Provide the one application router. */
export default function App(): JSX.Element {
  return <BrowserRouter><RoutedApp /></BrowserRouter>;
}
