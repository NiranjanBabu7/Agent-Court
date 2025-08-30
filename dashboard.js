import { useState, useEffect } from "react";

export default function Dashboard() {
  const [disputes, setDisputes] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/disputes/")
      .then(res => res.json())
      .then(data => setDisputes(data))
  }, []);

  return (
    <div className="p-10">
      <h2 className="text-2xl font-bold">Dispute Dashboard</h2>
      <div className="mt-6 grid gap-4">
        {disputes.map((d, i) => (
          <div key={i} className="p-4 border rounded-lg shadow">
            <p><strong>Issue:</strong> {d.issue_type}</p>
            <p><strong>Status:</strong> {d.status}</p>
            <p><strong>Notice:</strong> {d.notice}</p>
            <p><strong>Negotiation:</strong> {d.negotiation_strategy}</p>
          </div>
        ))}
      </div>
    </div>
  )
}
