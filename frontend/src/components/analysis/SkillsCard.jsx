export default function SkillsCard({
    title,
    skills,
}) {

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8">

            <h2 className="text-xl font-semibold text-white">

                {title}

            </h2>

            <div className="flex flex-wrap gap-3 mt-6">

                {skills.map((skill) => (

                    <span
                        key={skill}
                        className="px-4 py-2 rounded-full bg-indigo-600 text-white"
                    >
                        {skill}
                    </span>

                ))}

            </div>

        </div>

    );

}