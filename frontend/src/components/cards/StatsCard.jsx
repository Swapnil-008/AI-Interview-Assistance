export default function StatsCard({
    title,
    value,
    subtitle,
}) {
    return (
        <div className="group bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-6 hover:border-indigo-500 hover:shadow-lg hover:shadow-indigo-500/10 transition-all duration-300 hover:-translate-y-1">

            <p className="text-slate-400 text-sm">

                {title}

            </p>

            <h2 className="text-4xl font-bold text-white mt-4">

                {value}

            </h2>

            <div className="w-full h-2 rounded-full bg-slate-800 mt-6">

                <div className="h-2 rounded-full bg-indigo-500 w-3/4"></div>

            </div>

            <p className="text-slate-500 text-sm mt-5">

                {subtitle}

            </p>

        </div>
    );
}