import React from "react";

export default function ResultCard({ result }) {
  if (!result) return null;

  return (
    <div className="mt-6 bg-white rounded-xl shadow p-6 border border-gray-100">
      <h3 className="text-lg font-semibold text-brand-dark mb-4">
        AI Prediction Result
      </h3>

      <div className="space-y-3">
        <Row label="Product Category" value={result.product_category} />
        <Row label="Product Description" value={result.product_description} />
        <Row label="Confidence Score" value={result.confidence_score} />

        {result.brand_detection && (
          <div className="bg-blue-50 rounded-lg p-3 space-y-1">
            <p className="text-sm font-semibold text-brand-dark mb-1">
              Brand &amp; Model Detection (Gemini Vision)
            </p>
            <Row label="Brand" value={result.brand_detection.brand} />
            <Row label="Model" value={result.brand_detection.model} />
            <Row label="Visible Specs" value={result.brand_detection.visible_specs} />
          </div>
        )}
        <div>
          <span className="font-medium text-gray-700">Keywords: </span>
          <div className="flex flex-wrap gap-2 mt-1">
            {result.keywords?.map((kw, i) => (
              <span
                key={i}
                className="bg-blue-100 text-brand-dark text-xs px-3 py-1 rounded-full"
              >
                {kw}
              </span>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
}

function Row({ label, value }) {
  return (
    <div className="flex flex-col sm:flex-row sm:justify-between border-b border-gray-100 pb-2">
      <span className="font-medium text-gray-700">{label}</span>
      <span className="text-gray-900 sm:text-right">{value}</span>
    </div>
  );
}
