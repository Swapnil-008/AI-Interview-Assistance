import { Link } from "react-router-dom";
import { FileText, Briefcase, BrainCircuit } from "lucide-react";

const actions = [
    {
        title: "Upload Resume",
        description: "Upload or update your latest resume.",
        icon: FileText,
        to: "/resume",
    },
    {
        title: "Upload Job",
        description: "Paste or upload a Job Description.",
        icon: Briefcase,
        to: "/jobs",
    },
    {
        title: "AI Analysis",
        description: "View AI-powered recruitment insights.",
        icon: BrainCircuit,
        to: "/matching/jobs",
    },
];

export default function QuickActions() {
    return (
        <div className="mt-10">

            <h2 className="text-2xl font-bold text-white mb-6">
                Quick Actions
            </h2>

            <div className="grid md:grid-cols-3 gap-6">

                {actions.map((action) => {

                    const Icon = action.icon;

                    return (

                        <Link
                            key={action.title}
                            to={action.to}
                            className="group bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-6 hover:border-indigo-500 hover:-translate-y-1 transition duration-300"
                        >

                            <div className="w-14 h-14 rounded-xl bg-indigo-600 flex items-center justify-center mb-5">

                                <Icon className="text-white" size={28} />

                            </div>

                            <h3 className="text-white font-semibold text-xl">

                                {action.title}

                            </h3>

                            <p className="text-slate-400 mt-3 leading-7">

                                {action.description}

                            </p>

                        </Link>

                    );

                })}

            </div>

        </div>
    );
}