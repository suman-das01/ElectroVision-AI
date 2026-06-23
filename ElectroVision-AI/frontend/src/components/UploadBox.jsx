import React, { useRef } from "react";

export default function UploadBox({ onImageSelected, previewUrl }) {
  const inputRef = useRef(null);

  const handleFile = (file) => {
    if (file && file.type.startsWith("image/")) {
      onImageSelected(file);
    }
  };

  return (
    <div
      onDragOver={(e) => e.preventDefault()}
      onDrop={(e) => {
        e.preventDefault();
        handleFile(e.dataTransfer.files[0]);
      }}
      onClick={() => inputRef.current.click()}
      className="border-2 border-dashed border-brand rounded-xl p-8 text-center cursor-pointer hover:bg-blue-50 transition"
    >
      <input
        ref={inputRef}
        type="file"
        accept="image/*"
        className="hidden"
        onChange={(e) => handleFile(e.target.files[0])}
      />
      {previewUrl ? (
        <img
          src={previewUrl}
          alt="preview"
          className="max-h-64 mx-auto rounded-lg shadow"
        />
      ) : (
        <div className="text-gray-500">
          <p className="font-medium">Click or drag an electronics product image here</p>
          <p className="text-sm mt-1">JPG, PNG supported</p>
        </div>
      )}
    </div>
  );
}
