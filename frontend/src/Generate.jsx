import { useState } from "react";

export default function Generate() {
  const [url, setUrl] = useState("");
  const [data, setData] = useState(null);

  const generateQuiz = async () => {
    const res = await fetch(
      `http://localhost:8000/generate?url=${url}`,
      { method: "POST" }
    );
    setData(await res.json());
  };

  return (
    <div>
      <input
        style={{ width: "60%" }}
        placeholder="Enter Wikipedia URL"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
      />
      <button onClick={generateQuiz}>Generate</button>

      {data && data.quiz.map((q, i) => (
        <div key={i} style={{ border: "1px solid #ccc", margin: 10, padding: 10 }}>
          <h4>{q.question}</h4>
          <ul>
            {q.options.map((o, idx) => (
              <li key={idx}>{o}</li>
            ))}
          </ul>
          <b>Answer:</b> {q.answer}
          <p>{q.explanation}</p>
          <small>Difficulty: {q.difficulty}</small>
        </div>
      ))}
    </div>
  );
}
