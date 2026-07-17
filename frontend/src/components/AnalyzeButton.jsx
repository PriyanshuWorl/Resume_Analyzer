export default function AnalyzeButton({
  onClick,
  loading,
}) {
  return (
    <button
      onClick={onClick}
      disabled={loading}
      className="
        w-full
        py-5
        rounded-2xl
        bg-blue-600
        hover:bg-blue-700
        text-white
        text-xl
        font-bold
        shadow-md
        transition
        disabled:bg-blue-300
      "
    >
      {loading ? "Analyzing..." : "Analyze Resume"}
    </button>
  );
}