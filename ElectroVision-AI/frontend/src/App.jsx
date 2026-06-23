import React, { useState } from "react";
import axios from "axios";
import UploadBox from "./components/UploadBox.jsx";
import ResultCard from "./components/ResultCard.jsx";

const API_URL = "http://localhost:5000/analyze";

export default function App() {
  const [file, setFile] = useState(null);
  const [previewUrl, setPreviewUrl] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleImageSelected = (selectedFile) => {
    setFile(selectedFile);
    setPreviewUrl(URL.createObjectURL(selectedFile));
    setResult(null);
    setError(null);
  };

  const handleAnalyze = async () => {
    if (!file) return;
    setLoading(true);
    setError(null);
    try {
      const formData = new FormData();
      formData.append("image", file);
      const res = await axios.post(API_URL, formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setResult(res.data);
    } catch (err) {
      setError(
        err.response?.data?.error ||
          "Could not reach the backend. Make sure the Flask server is running on http://localhost:5000"
      );
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col items-center py-12 px-4">
      <header className="text-center mb-10">
        <h1 className="text-3xl font-bold text-brand-dark">ElectroVision AI</h1>
        <p className="text-gray-600 mt-2">
          Multimodal Product Understanding for Electronics E-Commerce
        </p>
      </header>

      <main className="w-full max-w-xl">
        <UploadBox onImageSelected={handleImageSelected} previewUrl={previewUrl} />

        <button
          onClick={handleAnalyze}
          disabled={!file || loading}
          className="mt-4 w-full bg-brand hover:bg-brand-dark disabled:bg-gray-300 text-white font-medium py-3 rounded-lg transition"
        >
          {loading ? "Analyzing image..." : "Analyze Product Image"}
        </button>

        {error && (
          <p className="mt-4 text-red-600 text-sm text-center">{error}</p>
        )}

        <ResultCard result={result} />
      </main>

      <footer className="mt-16 text-xs text-gray-400">
        Built with CLIP + BLIP \u00b7 React + Flask \u00b7 ElectroVision AI
      </footer>
    </div>
  );
}
