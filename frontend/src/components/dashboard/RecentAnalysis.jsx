import { Link } from "react-router-dom";
import { ArrowRight } from "lucide-react";

const analyses = [
    {
        company: "Microsoft",
        role: "Software Engineer",
        score: 82,
        status: "Completed",
    },
    {
        company: "Amazon",
        role: "Backend Engineer",
        score: 76,
        status: "Completed",
    },
    {
        company: "Google",
        role: "SWE Intern",
        score: 69,
        status: "Completed",
    },
];

export default function RecentAnalysis() {
    return (
        <div className="mt-10 bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-3xl p-8">

            <div className="flex items-center justify-between mb-8">

                <h2 className="text-2xl font-bold text-white">
                    Recent Analysis
                </h2>

                <button className="text-indigo-400 hover:text-indigo-300 text-sm font-medium">
                    View All
                </button>

            </div>

            <div className="space-y-4">

                {analyses.map((item) => (

                    <div
                        key={item.company}
                        className="flex items-center justify-between bg-slate-950/50 border border-slate-800 rounded-2xl p-5 hover:border-indigo-500 hover:bg-slate-900 transition duration-300"
                    >

                        {/* Left Section */}
                        <div>

                            <h3 className="text-white text-lg font-semibold">
                                {item.company}
                            </h3>

                            <p className="text-slate-400 mt-1">
                                {item.role}
                            </p>

                        </div>

                        {/* Right Section */}
                        <div className="flex items-center gap-6">

                            <span className="px-4 py-2 rounded-full bg-indigo-600 text-white font-semibold">
                                {item.score}%
                            </span>

                            <span className="text-green-400 text-sm">
                                {item.status}
                            </span>

                            <Link
                                to="/matching/jobs"
                                className="flex items-center gap-2 text-indigo-400 hover:text-indigo-300 transition"
                            >
                                View
                                <ArrowRight size={18} />
                            </Link>

                        </div>

                    </div>

                ))}

            </div>

        </div>
    );
}