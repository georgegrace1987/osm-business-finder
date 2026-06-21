import { useState } from "react";
import { buildResultsExportUrl } from "../api/client";
import type { SearchResponse } from "../types";

type ResultsPageProps = {
  latestSearch: SearchResponse | null;
};

export default function ResultsPage({ latestSearch }: ResultsPageProps) {
  const [classification, setClassification] = useState("");

  if (!latestSearch) {
    return <p className="empty-state">Run a search first to view business results.</p>;
  }

  const filteredBusinesses = latestSearch.businesses.filter((business) =>
    classification ? business.classification === classification : true
  );

  const classifications = [...new Set(latestSearch.businesses.map((business) => business.classification))].sort();

  return (
    <section>
      <div className="section-header">
        <div>
          <h2>Results</h2>
          <p className="section-copy">
            {latestSearch.city}, {latestSearch.locality} within {latestSearch.radius_meters} meters.
          </p>
        </div>
        <a
          className="secondary-button link-button"
          href={buildResultsExportUrl(latestSearch.search_id, classification || undefined)}
        >
          Download CSV
        </a>
      </div>

      <label className="filter-inline">
        <span>Classification</span>
        <select value={classification} onChange={(event) => setClassification(event.target.value)}>
          <option value="">All</option>
          {classifications.map((option) => (
            <option key={option} value={option}>
              {option}
            </option>
          ))}
        </select>
      </label>

      <div className="table-wrap">
        <table>
          <thead>
            <tr>
              <th>Name</th>
              <th>Classification</th>
              <th>Address</th>
              <th>Phone</th>
              <th>Website</th>
            </tr>
          </thead>
          <tbody>
            {filteredBusinesses.map((business) => (
              <tr key={`${business.osm_type}-${business.osm_id}`}>
                <td>{business.business_name}</td>
                <td>{business.classification}</td>
                <td>{business.address || "-"}</td>
                <td>{business.phone || "-"}</td>
                <td>
                  {business.website ? (
                    <a href={business.website} target="_blank" rel="noreferrer">
                      Open
                    </a>
                  ) : (
                    "-"
                  )}
                </td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </section>
  );
}
