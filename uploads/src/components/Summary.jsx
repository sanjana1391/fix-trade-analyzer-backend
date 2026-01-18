export default function Summary({ summary }) {
  if (!summary) return null;
  return (
    <div>
      <h3>Summary</h3>
      <p>{summary}</p>
    </div>
  );
}
