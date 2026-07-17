export default function MatchCard({ percentage }) {
  return (
    <div className="bg-white rounded-2xl shadow-md p-8 text-center">

      <h2 className="text-xl font-semibold text-slate-700">
        Match Percentage
      </h2>

      <div className="mt-6 text-6xl font-bold text-blue-600">
        {percentage}%
      </div>

    </div>
  );
}