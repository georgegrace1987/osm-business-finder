import { useState } from "react";
import SearchPage from "./pages/SearchPage";
import ResultsPage from "./pages/ResultsPage";
import HistoryPage from "./pages/HistoryPage";
import AdminPage from "./pages/AdminPage";
import type { SearchResponse } from "./types";

type TabKey = "search" | "results" | "history" | "admin";

const tabs: Array<{ key: TabKey; label: string }> = [
  { key: "search", label: "Search" },
  { key: "results", label: "Results" },
  { key: "history", label: "History" },
  { key: "admin", label: "Settings" }
];

export default function App() {
  const [activeTab, setActiveTab] = useState<TabKey>("search");
  const [latestSearch, setLatestSearch] = useState<SearchResponse | null>(null);

  return (
    <div className="app-shell">
      <header className="hero">
        <div>
          <p className="eyebrow">OSM Business Finder</p>
          <h1>Discover nearby businesses with search history and CSV exports.</h1>
          <p className="hero-copy">
            Search by city, locality, and radius, then review classifications and download the
            records your team needs.
          </p>
        </div>
      </header>

      <nav className="tab-bar" aria-label="Primary">
        {tabs.map((tab) => (
          <button
            key={tab.key}
            className={tab.key === activeTab ? "tab active" : "tab"}
            onClick={() => setActiveTab(tab.key)}
            type="button"
          >
            {tab.label}
          </button>
        ))}
      </nav>

      <main className="content-card">
        {activeTab === "search" && (
          <SearchPage
            onSearchComplete={(result) => {
              setLatestSearch(result);
              setActiveTab("results");
            }}
          />
        )}
        {activeTab === "results" && <ResultsPage latestSearch={latestSearch} />}
        {activeTab === "history" && (
          <HistoryPage
            onOpenSearch={(search) => {
              setLatestSearch(search);
              setActiveTab("results");
            }}
          />
        )}
        {activeTab === "admin" && <AdminPage />}
      </main>
    </div>
  );
}
