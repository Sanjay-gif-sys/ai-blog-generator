import { useState } from "react";
import "./App.css";

function App() {
  const [topic, setTopic] = useState("");
  const [blog, setBlog] = useState("");
  const [loading, setLoading] = useState(false);

  const generateBlog = async () => {
    if (!topic) return;

    setLoading(true);
    setBlog("");

    try {
      const response = await fetch("http://127.0.0.1:8000/generate-blog", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ topic })
      });

      const data = await response.json();
      setBlog(data.blog);
    } catch (error) {
      setBlog("Error generating blog");
    }

    setLoading(false);
  };

  return (
    <div className="container">
      <div className="card">
        <h1>✨ AI Blog Generator</h1>

        <input
          type="text"
          placeholder="Enter your blog topic..."
          value={topic}
          onChange={(e) => setTopic(e.target.value)}
        />

        <button onClick={generateBlog}>
          Generate Blog 🚀
        </button>

        {loading && <p className="loading">Generating blog... ⏳</p>}

        {blog && (
          <div className="output">
            <pre>{blog}</pre>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;