import { useState } from "react";

export default function Upload() {
  const [content, setContent] = useState("");

  const uploadContract = async () => {
    await fetch("http://localhost:8000/contracts/", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        user_id: "test-user",
        content: content,
        date_uploaded: new Date().toISOString()
      }),
    });
    alert("Contract uploaded!");
  };

  return (
    <div className="p-10">
      <h2 className="text-2xl font-semibold">Upload Contract</h2>
      <textarea 
        className="w-full h-40 p-3 border rounded-lg mt-4"
        value={content}
        onChange={(e) => setContent(e.target.value)}
        placeholder="Paste contract here..."
      />
      <button 
        onClick={uploadContract}
        className="mt-4 px-6 py-3 bg-green-600 text-white rounded-lg">
        Submit
      </button>
    </div>
  )
}
