import { useEffect, useState } from "react";
import {
  buildHistoryExportUrl,
  fetchHistory,
  fetchResults
} from "../api/client";
import type { SearchHistoryItem, SearchResponse } from "../types";

type HistoryPageProps = {
  onOpenSearch: (search: SearchResponse) => void;
};

export default function HistoryPage({ onOpenSearch }: HistoryPageProps) {
  const [history, setHistory] = useState<SearchHistoryItem[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    let ignore = false;

    async function loadHistory() {
      try {
        const response = await fetchHistory();
        if (!ignore) {
          setHistory(response.data);
        }
      } catch (requestError) {
        if (!ignore) {
          setError(requestError instanceof Error ? requestError.message : "Could not load search history.");
        }
      } finally {
        if (!ignore) {
          setIsLoading(false);
        }
      }
    }

    void loadHistory();

    return () => {
      ignore = true;
    };
  }, []);

  async function handleOpen(item: SearchHistoryItem) {
    try {
      const results = await fetchResults(item.search_id);
      onOpenSearch({
        search_id: item.search_id,
        city: item.city,
        locality: item.locality,
        radius_meters: item.radius_meters,
        total_results: item.total_results,
        businesses: results.data
      });
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Could not load search results.");
    }
  }

  if (isLoading) {
    return <p className="empty-state">Loading historical searches...</p>;
  }

  if (error) {
    return <p className="error-banner">{error}</p>;
  }

  return (
    <section>
      <h2>Historical Searches</h2>
      <p className="section-copy">Review previous searches and export the businesses captured at that time.</p>
      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>City</th>
              <th>Locality</th>
              <th>Radius</th>
              <th>Results</th>
              <th>Searched At</th>
              <th>Actions</th>
            </tr>
          </thead>
          <tbody>
            {history.map((item) => (
              <tr key={item.search_id}>
                <td>{item.city}</td>
                <td>{item.locality}</td>
                <td>{item.radius_meters} m</td>
                <td>{item.total_results}</td>
                <td>{new Date(item.searched_at).toLocaleString()}</td>
                <td className="action-cell">
                  <button className="secondary-button" type="button" onClick={() => void handleOpen(item)}>
                    Open
                  </button>
                  <a className="secondary-button link-button" href={buildHistoryExportUrl(item.search_id)}>
                    CSV
                  </a>
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
