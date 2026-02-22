import { useState } from "react";
import { createMeeting } from "../services/api";
import { useNavigate } from "react-router-dom";
function CreateMeeting() {
  const [title, setTitle] = useState("");
  const [type, setType] = useState("");
  const [transcript, setTranscript] = useState("");
  const [loading, setLoading] = useState(false);
  const [status, setStatus] = useState("");
  const navigate = useNavigate();
  const handleSubmit = async () => {
  try {
    setLoading(true);
    setStatus("Generating AI summary...");

    const response = await createMeeting({
      title,
      meeting_type: type,
      transcript,
    });

    console.log(response);

    setStatus(" Meeting created successfully!");
  } catch (error) {
    console.error(error);
    setStatus("Failed to create meeting.");
  } finally {
    setLoading(false);
  }
};



  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-950 to-slate-900 flex items-center justify-center px-6">
      
      <div className="w-full max-w-2xl bg-slate-900 border border-slate-800 rounded-2xl p-10 shadow-2xl">
        
        <h1 className="text-3xl font-bold mb-8 text-white">
          Create New Meeting
        </h1>

        <div className="space-y-6">

          {/* Title */}
          <div>
            <label className="block text-sm text-slate-400 mb-2">
              Meeting Title
            </label>
            <input
              type="text"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
              placeholder="Enter meeting title"
            />
          </div>

          {/* Meeting Type */}
<div>
  <label className="block text-sm text-slate-400 mb-2">
    Meeting Type
  </label>

  <select
    value={type}
    onChange={(e) => setType(e.target.value)}
    className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500 appearance-none"
  >
    <option value="">Select meeting type</option>
    <option value="Team Meeting">Team Meeting</option>
    <option value="Interview">Interview</option>
    <option value="Client Call">Client Call</option>
    <option value="Standup">Standup</option>
  </select>
</div>

          {/* Transcript */}
          <div>
            <label className="block text-sm text-slate-400 mb-2">
              Transcript (Optional)
            </label>
            <textarea
              value={transcript}
              onChange={(e) => setTranscript(e.target.value)}
              rows="4"
              className="w-full bg-slate-800 border border-slate-700 rounded-lg px-4 py-3 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
              placeholder="Paste transcript here..."
            />
          </div>

          {/* File Upload */}
          <div>
            <label className="block text-sm text-slate-400 mb-2">
              Upload Recording
            </label>
            <input
              type="file"
              className="w-full text-slate-300"
            />
          </div>

          {/* Button */}
            <button
              onClick={handleSubmit}
              disabled={loading}
                className={`w-full py-3 rounded-lg font-semibold transition duration-300 flex items-center justify-center gap-2
                ${loading ? "bg-indigo-400 cursor-not-allowed" : "bg-indigo-600 hover:bg-indigo-500"}
                `}
              >
              {loading && (
               <div className="w-5 h-5 border-2 border-white border-t-transparent rounded-full animate-spin"></div>
              )}

              {loading ? "Processing..." : "Generate AI Summary"}
              
            </button>
            <button
                onClick={() => navigate("/dashboard")}
                 className="w-full mt-4 py-3 rounded-lg font-semibold bg-slate-800 border border-slate-700 hover:bg-slate-700 transition duration-300 text-white"
                    >
                  See All Summary
                </button>

        </div>
      </div>
    </div>
  );
}

export default CreateMeeting;
