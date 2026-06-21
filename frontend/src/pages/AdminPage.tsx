export default function AdminPage() {
  return (
    <section>
      <h2>Settings</h2>
      <p className="section-copy">
        Backend settings are currently driven by environment variables such as
        <code> DATABASE_URL</code>, <code>NOMINATIM_URL</code>, and <code>OVERPASS_URL</code>.
      </p>
      <div className="admin-card">
        <p>Recommended next step: add a small admin API for editable classification mappings.</p>
      </div>
    </section>
  );
}
