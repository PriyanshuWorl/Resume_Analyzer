export default function JobDescriptionInput({
  value,
  onChange,
}) {
  return (
    <div className="bg-white rounded-2xl shadow-md p-8">

      <h2 className="text-2xl font-bold text-slate-700">
        Job Description
      </h2>

      <textarea
        rows={15}
        value={value}
        onChange={(e) => onChange(e.target.value)}
        placeholder="Paste the job description here..."
        className="
          mt-6
          w-full
          rounded-xl
          border
          border-slate-300
          p-5
          text-lg
          resize-none
          outline-none
          focus:ring-2
          focus:ring-blue-500
        "
      />

    </div>
  );
}