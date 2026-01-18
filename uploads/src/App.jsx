import { useState } from "react";
import UploadZip from "./components/UploadZip";
import TradeSearch from "./components/TradeSearch";
import Lifecycle from "./components/Lifecycle";
import Summary from "./components/Summary";
import Anomalies from "./components/Anomalies";

function App() {
  const [tradeId, setTradeId] = useState("");
  const [lifecycle, setLifecycle] = useState(null);
  const [summary, setSummary] = useState(null);
  const [anomalies, setAnomalies] = useState([]);

  const analyzeTrade = async () => {
    const lifecycleRes = await fetch(
      `http://127.0.0.1:8001/api/lifecycle?trade_id=${tradeId}`
    ).then(r => r.json());

    const summaryRes = await fetch(
      `http://127.0.0.1:8001/api/summary?trade_id=${tradeId}`
    ).then(r => r.json());

    const anomalyRes = await fetch(
      `http://127.0.0.1:8001/api/anomalies?trade_id=${tradeId}`
    ).then(r => r.json());

    setLifecycle(lifecycleRes);
    setSummary(summaryRes.summary);
    setAnomalies(anomalyRes.issues || []);
  };

  return (
    <div style={{ padding: "20px" }}>
      <h1>FIX Trade Analyzer</h1>
      <UploadZip onUpload={() => alert("ZIP uploaded")} />
      <TradeSearch tradeId={tradeId} setTradeId={setTradeId} onAnalyze={analyzeTrade} />
      <Lifecycle data={lifecycle} />
      <Summary summary={summary} />
      <Anomalies issues={anomalies} />
    </div>
  );
}

export default App;
