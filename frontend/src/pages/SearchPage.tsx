import { useState } from "react";
import type { FormEvent } from "react";
import { searchBusinesses } from "../api/client";
import type { SearchResponse } from "../types";

type SearchPageProps = {
  onSearchComplete: (result: SearchResponse) => void;
};

const cityOptions = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Pune", "Kolkata"];

export default function SearchPage({ onSearchComplete }: SearchPageProps) {
  const [city, setCity] = useState(cityOptions[0]);
  const [locality, setLocality] = useState("Andheri West");
  const [radius, setRadius] = useState(1000);
  const [error, setError] = useState<string | null>(null);
  const [isLoading, setIsLoading] = useState(false);

  async function handleSubmit(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setError(null);
    setIsLoading(true);

    try {
      const result = await searchBusinesses({
        city,
        locality,
        radius_meters: radius
      });
      onSearchComplete(result);
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "Search failed.");
    } finally {
      setIsLoading(false);
    }
  }

  const mapUrl = `https://www.openstreetmap.org/export/embed.html?query=${encodeURIComponent(
    `${locality}, ${city}, India`
  )}`;

  return (
    <div className="page-grid">
      <section>
        <h2>Search Businesses</h2>
        <p className="section-copy">Run a fresh OSM search and immediately review the returned data.</p>
        <form className="form-grid" onSubmit={handleSubmit}>
          <label>
            <span>City</span>
            <select value={city} onChange={(event) => setCity(event.target.value)}>
              {cityOptions.map((option) => (
                <option key={option} value={option}>
                  {option}
                </option>
              ))}
            </select>
          </label>

          <label>
            <span>Locality</span>
            <input value={locality} onChange={(event) => setLocality(event.target.value)} required />
          </label>

          <label>
            <span>Radius (meters)</span>
            <input
              type="number"
              min={100}
              max={50000}
              step={100}
              value={radius}
              onChange={(event) => setRadius(Number(event.target.value))}
              required
            />
          </label>

          <div className="button-row">
            <button className="primary-button" type="submit" disabled={isLoading}>
              {isLoading ? "Searching..." : "Search"}
            </button>
            <button
              className="secondary-button"
              type="button"
              onClick={() => {
                setCity(cityOptions[0]);
                setLocality("Andheri West");
                setRadius(1000);
                setError(null);
              }}
            >
              Reset
            </button>
          </div>
        </form>

        {error ? <p className="error-banner">{error}</p> : null}
      </section>

      <section>
        <h2>Map Preview</h2>
        <p className="section-copy">Preview the selected city and locality before searching.</p>
        <iframe className="map-frame" src={mapUrl} title="Location preview" loading="lazy" />
      </section>
    </div>
  );
}
