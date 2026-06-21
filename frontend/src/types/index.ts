export type Business = {
  business_id?: string;
  business_name: string;
  classification: string;
  address?: string | null;
  email?: string | null;
  phone?: string | null;
  website?: string | null;
  latitude: number;
  longitude: number;
  osm_id: string;
  osm_type: string;
  review_comments?: string | null;
};

export type SearchResponse = {
  search_id: string;
  city: string;
  locality: string;
  radius_meters: number;
  total_results: number;
  businesses: Business[];
};

export type SearchHistoryItem = {
  search_id: string;
  city: string;
  locality: string;
  radius_meters: number;
  total_results: number;
  searched_at: string;
};

export type PaginatedResponse<T> = {
  total_records: number;
  page: number;
  page_size: number;
  data: T[];
};
