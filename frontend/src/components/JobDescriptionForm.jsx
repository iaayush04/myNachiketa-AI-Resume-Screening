import { useState } from "react";
import api from "../services/api";

function JobDescriptionForm({ onSuccess }) {
  const [title, setTitle] = useState("");
  const [company, setCompany] = useState("");
  const [description, setDescription] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    try {
      const params = new URLSearchParams();

      params.append("title", title);
      params.append("company", company);
      params.append("description", description);

      const response = await api.post(
        "/job/upload",
        params,
        {
          headers: {
            "Content-Type": "application/x-www-form-urlencoded",
          },
        }
      );

      alert("Job Description uploaded successfully!");

      console.log(response.data);

      if (onSuccess) onSuccess();

      setTitle("");
      setCompany("");
      setDescription("");

    } catch (err) {
      console.error(err);
      alert("Upload failed");
    }
  };

  return (
    <div
      style={{
        border: "1px solid #ddd",
        padding: "20px",
        marginBottom: "30px",
        borderRadius: "8px",
      }}
    >
      <h2>Job Description</h2>

      <form onSubmit={handleSubmit}>

        <input
          type="text"
          placeholder="Job Title"
          value={title}
          onChange={(e) => setTitle(e.target.value)}
          style={{ width: "100%", marginBottom: "10px", padding: "8px" }}
        />

        <input
          type="text"
          placeholder="Company"
          value={company}
          onChange={(e) => setCompany(e.target.value)}
          style={{ width: "100%", marginBottom: "10px", padding: "8px" }}
        />

        <textarea
          rows="8"
          placeholder="Paste Job Description..."
          value={description}
          onChange={(e) => setDescription(e.target.value)}
          style={{ width: "100%", padding: "8px" }}
        />

        <button
          type="submit"
          style={{
            marginTop: "15px",
            padding: "10px 20px",
            cursor: "pointer",
          }}
        >
          Analyze Candidates
        </button>

      </form>
    </div>
  );
}

export default JobDescriptionForm;