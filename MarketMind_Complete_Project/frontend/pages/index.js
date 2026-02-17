import { useState } from "react";
import axios from "axios";

export default function Home() {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const askAI = async () => {
    const res = await axios.post("http://127.0.0.1:8000/ask/", null, {
      params: { question }
    });
    setAnswer(res.data.answer);
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>MarketMind AI</h1>
      
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        placeholder="Ask about company knowledge..."
        style={{ width: 400, padding: 10 }}
      />
      
      <button onClick={askAI} style={{ marginLeft: 10 }}>
        Ask
      </button>

      <p><b>Answer:</b> {answer}</p>
    </div>
  );
}
