export default function VerdictCard({ verdict, reasons }) {
  const verdictStyles = {
    "Qualified": {
      bg: "bg-green-100",
      text: "text-green-700",
      border: "border-green-500",
    },
    "Almost There": {
      bg: "bg-yellow-100",
      text: "text-yellow-700",
      border: "border-yellow-500",
    },
    "Not Yet": {
      bg: "bg-red-100",
      text: "text-red-700",
      border: "border-red-500",
    },
  };

  const style =
    verdictStyles[verdict] || {
      bg: "bg-gray-100",
      text: "text-gray-700",
      border: "border-gray-500",
    };

  return (
    <div className={`rounded-xl shadow-md border-l-8 ${style.border} ${style.bg} p-6`}>
      <h2 className="text-2xl font-bold mb-4">
        Fit Verdict
      </h2>

      <div className={`text-3xl font-bold mb-6 ${style.text}`}>
        {verdict}
      </div>

      <ul className="space-y-3">
        {reasons.map((reason, index) => (
          <li key={index} className="flex items-start gap-2">
            <span className="text-green-600 font-bold">✓</span>
            <span>{reason}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}