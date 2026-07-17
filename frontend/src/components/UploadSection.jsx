import { Upload } from "lucide-react";

export default function UploadSection({ file, onFileChange }) {
  return (
    <div className="bg-white rounded-2xl shadow-md p-8">

      <h2 className="text-2xl font-bold text-slate-700">
        Resume
      </h2>

      <label
        className="
          mt-6
          h-72
          border-2
          border-dashed
          border-blue-300
          rounded-xl
          flex
          flex-col
          justify-center
          items-center
          cursor-pointer
          hover:bg-blue-50
          transition
        "
      >

        <Upload size={60} className="text-blue-600" />

        <p className="mt-4 text-xl font-semibold">
          Drag & Drop Resume
        </p>

        <p className="text-gray-500">
          or click to browse
        </p>

        <p className="mt-2 text-sm text-gray-400">
          PDF or DOCX
        </p>

        {file && (
          <p className="mt-6 text-green-600 font-medium">
            ✓ {file.name}
          </p>
        )}

        <input
          hidden
          type="file"
          accept=".pdf,.docx"
          onChange={(e) => onFileChange(e.target.files[0])}
        />

      </label>

    </div>
  );
}