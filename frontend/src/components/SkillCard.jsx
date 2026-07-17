export default function SkillsCard({
  title,
  skills,
  color,
}) {
  return (
    <div className="bg-white rounded-2xl shadow-md p-8">

      <h2 className="text-xl font-semibold mb-6">
        {title}
      </h2>

      <div className="flex flex-wrap gap-3">

        {skills.map((skill) => (
          <span
            key={skill}
            className={`px-4 py-2 rounded-full text-white ${color}`}
          >
            {skill}
          </span>
        ))}

      </div>

    </div>
  );
}