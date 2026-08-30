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
