export default function Lifecycle({ data }) {
  if (!data || !data.lifecycle) return null;

  return (
    <div>
      <h3>Lifecycle</h3>
      <ul>
        {data.lifecycle.map((e, i) => (
          <li key={i}>{e.timestamp} → {e.event}</li>
        ))}
      </ul>
    </div>
  );
}
