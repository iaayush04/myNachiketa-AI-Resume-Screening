import { useEffect, useState } from "react";
import axios from "axios";
import api from "../services/api";

import UploadCSV from "../components/UploadCSV";
import UploadTestResults from "../components/UploadTestResults";
import JobDescriptionForm from "../components/JobDescriptionForm";

function Dashboard() {
  const [candidates, setCandidates] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    fetchCandidates();
  }, []);

  const fetchCandidates = async () => {
    try {
      setLoading(true);
      const response = await api.get("/ranked-candidates/");
      setCandidates(response.data);
    } catch (error) {
      console.error(error);
      alert("Failed to fetch candidates");
    } finally {
      setLoading(false);
    }
  };

  const generateShortlist = async () => {
    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/shortlist/generate"
      );

      alert(response.data.message);

      fetchCandidates();
    } catch (error) {
      console.error(error);
      alert("Failed to generate shortlist");
    }
  };

  return (
    <div style={{ padding: "30px" }}>
      <h1>AI Resume Screening Dashboard</h1>

      <h3>Welcome Recruiter 👋</h3>

      <p>
        Ranked candidates based on Resume Score, GitHub Score and Final Score.
      </p>

      <hr />

      {/* Upload Components */}

      <UploadCSV onSuccess={fetchCandidates} />

      <JobDescriptionForm />

      <UploadTestResults onSuccess={fetchCandidates} />

      <button
        onClick={generateShortlist}
        style={{
          padding: "10px 20px",
          marginTop: "15px",
          marginBottom: "20px",
          cursor: "pointer",
          backgroundColor: "#4CAF50",
          color: "white",
          border: "none",
          borderRadius: "5px",
        }}
      >
        Generate Shortlist
      </button>

      {loading ? (
        <h2>Loading...</h2>
      ) : (
        <table
          border="1"
          cellPadding="10"
          style={{
            width: "100%",
            borderCollapse: "collapse",
            marginTop: "20px",
          }}
        >
          <thead>
            <tr>
              <th>Rank</th>
              <th>Name</th>
              <th>Email</th>
              <th>Resume Score</th>
              <th>GitHub Score</th>
              <th>Logical Score</th>
              <th>Coding Score</th>
              <th>Final Score</th>
              <th>Shortlisted</th>
            </tr>
          </thead>

          <tbody>
            {candidates.length === 0 ? (
              <tr>
                <td colSpan="9" style={{ textAlign: "center" }}>
                  No candidates found
                </td>
              </tr>
            ) : (
              candidates.map((candidate) => (
                <tr key={candidate.id}>
                  <td>{candidate.rank}</td>
                  <td>{candidate.name}</td>
                  <td>{candidate.email}</td>
                  <td>{candidate.resume_score}</td>
                  <td>{candidate.github_score}</td>
                  <td>{candidate.logical_score}</td>
                  <td>{candidate.coding_score}</td>
                  <td>
                    <strong>{candidate.final_score}</strong>
                  </td>
                  <td>
                    {candidate.shortlisted === "Yes" ? "✅ Yes" : "❌ No"}
                  </td>
                </tr>
              ))
            )}
          </tbody>
        </table>
      )}
    </div>
  );
}

export default Dashboard;