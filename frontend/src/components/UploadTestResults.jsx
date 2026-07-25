import { useState } from "react";
import axios from "axios";

function UploadTestResults({ onSuccess }) {
  const [file, setFile] = useState(null);
  const [uploading, setUploading] = useState(false);

  const uploadResults = async () => {
    if (!file) {
      alert("Please select a CSV file.");
      return;
    }

    const formData = new FormData();
    formData.append("file", file);

    try {
      setUploading(true);

      const res = await axios.post(
        "http://127.0.0.1:8000/test-results/upload",
        formData,
        {
          headers: {
            "Content-Type": "multipart/form-data",
          },
        }
      );

      alert(res.data.message);

      setFile(null);

      if (onSuccess) {
        onSuccess();
      }
    } catch (err) {
      console.error(err);
      alert("Test Results Upload Failed");
    } finally {
      setUploading(false);
    }
  };

  return (
    <div
      style={{
        border: "1px solid #ddd",
        padding: "15px",
        marginBottom: "20px",
        borderRadius: "8px",
      }}
    >
      <h3>📊 Upload Test Results</h3>

      <input
        type="file"
        accept=".csv"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <br />
      <br />

      <button
        onClick={uploadResults}
        disabled={uploading}
        style={{
          padding: "8px 18px",
          cursor: "pointer",
        }}
      >
        {uploading ? "Uploading..." : "Upload Results"}
      </button>
    </div>
  );
}

export default UploadTestResults;