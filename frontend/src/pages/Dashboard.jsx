import { useEffect, useState } from "react";
import { getMeetings } from "../services/api";

function Dashboard() {
  const [meetings, setMeetings] = useState([]);

  useEffect(() => {
    fetchMeetings();
  }, []);

  const fetchMeetings = async () => {
    const data = await getMeetings();
    setMeetings(data);
  };

  return (
    <div className="min-h-screen bg-slate-950 text-white px-6 py-12">
      
      {/* Header */}
      <div className="max-w-6xl mx-auto mb-12">
        <h1 className="text-4xl font-bold tracking-tight">
          Meeting Dashboard
        </h1>
        <p className="text-slate-400 mt-2">
          Manage and review all your AI meeting summaries
        </p>
      </div>

      {/* Meetings Grid */}
      <div className="max-w-6xl mx-auto grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
        {meetings.map((meeting) => (
          <div
            key={meeting.id}
            className="bg-slate-900 border border-slate-800 rounded-2xl p-6 hover:border-indigo-500 transition-all duration-300 shadow-md"
          >
            {/* Title */}
            <h2 className="text-lg font-semibold mb-3 truncate">
              {meeting.title}
            </h2>

            {/* Type Badge */}
            <span className="inline-block text-xs px-3 py-1 rounded-full bg-indigo-600/20 text-indigo-400 mb-4">
              {meeting.meeting_type}
            </span>

            {/* Summary */}
            <p className="text-sm text-slate-400 mb-6 line-clamp-3">
              {meeting.ai_output?.summary || "No summary available yet."}
            </p>

            {/* Button */}
            <button className="w-full bg-indigo-600 hover:bg-indigo-500 text-sm py-2 rounded-lg font-medium transition">
              View Details →
            </button>
          </div>
        ))}
      </div>
    </div>
  );
}

export default Dashboard;
