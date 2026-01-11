import { useState } from "react";
import Generate from "./Generate";
import History from "./History";

export default function App() {
  const [tab, setTab] = useState("generate");

  return (
    <div style={{ padding: 20 }}>
      <h2>Wiki Quiz App</h2>

      <button onClick={() => setTab("generate")}>Generate Quiz</button>
      <button onClick={() => setTab("history")}>History</button>

      <hr />

      {tab === "generate" ? <Generate /> : <History />}
    </div>
  );
}
