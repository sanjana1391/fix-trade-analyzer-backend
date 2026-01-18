export default function Anomalies({ issues }) {
  if (!issues || issues.length === 0) return <p>No anomalies detected</p>;
  return (
    <div>
      <h3>Anomalies</h3>
      <ul>
        {issues.map((a, i) => (
          <li key={i}>⚠️ {a.message}</li>
        ))}
      </ul>
    </div>
  );
}
