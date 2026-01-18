export default function TradeSearch({ tradeId, setTradeId, onAnalyze }) {
  return (
    <div>
      <input
        placeholder="Enter Trade ID"
        value={tradeId}
        onChange={(e) => setTradeId(e.target.value)}
      />
      <button onClick={onAnalyze}>Analyze</button>
    </div>
  );
}
