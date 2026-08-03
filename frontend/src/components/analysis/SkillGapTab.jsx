import { useEffect, useState } from "react";
import { getSkillGap } from "../../api/services/skillGapApi";

export default function SkillGapTab({ jobDocumentId }) {

    const [data, setData] = useState(() => {

        const cached = sessionStorage.getItem(
            `skill-gap-${jobDocumentId}`
        );

        return cached ? JSON.parse(cached) : null;

    });

    const [loading, setLoading] = useState(!data);
    const [error, setError] = useState("");

    useEffect(() => {

        if (data) return;

        fetchSkillGap();

        // eslint-disable-next-line react-hooks/exhaustive-deps

    }, [jobDocumentId]);

    async function fetchSkillGap() {

        try {

            setLoading(true);
            setError("");

            const response = await getSkillGap(
                jobDocumentId
            );

            setData(response);

            sessionStorage.setItem(
                `skill-gap-${jobDocumentId}`,
                JSON.stringify(response)
            );

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to load skill gap analysis."
            );

        } finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (

            <div className="flex justify-center py-20">

                <div className="text-center">

                    <div className="w-12 h-12 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin mx-auto"></div>

                    <p className="text-slate-400 mt-4">

                        Analyzing Skill Gap...

                    </p>

                </div>

            </div>

        );

    }

    if (error) {

        return (

            <div className="bg-red-500/10 border border-red-500 rounded-2xl p-6">

                <p className="text-red-400">

                    {error}

                </p>

            </div>

        );

    }

    return (

        <div className="space-y-6">

            {/* Overall Gap */}

            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                <h2 className="text-2xl font-bold text-white">

                    Overall Skill Gap

                </h2>

                <p className="text-slate-300 leading-8 mt-5">

                    {data.overall_gap}

                </p>

            </div>

            {/* Skills */}

            <div className="grid lg:grid-cols-2 gap-6">

                <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                    <h2 className="text-xl font-semibold text-white">

                        Matched Skills

                    </h2>

                    <div className="flex flex-wrap gap-3 mt-6">

                        {data.matched_skills.map((skill) => (

                            <span
                                key={skill}
                                className="px-4 py-2 rounded-full bg-green-500/20 text-green-400"
                            >
                                {skill}
                            </span>

                        ))}

                    </div>

                </div>

                <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                    <h2 className="text-xl font-semibold text-white">

                        Missing Skills

                    </h2>

                    <div className="flex flex-wrap gap-3 mt-6">

                        {data.missing_skills.map((skill) => (

                            <span
                                key={skill}
                                className="px-4 py-2 rounded-full bg-red-500/20 text-red-400"
                            >
                                {skill}
                            </span>

                        ))}

                    </div>

                </div>

            </div>

            {/* Learning Priorities */}

            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                <h2 className="text-2xl font-bold text-white">

                    Learning Priorities

                </h2>

                <div className="space-y-5 mt-6">

                    {data.learning_priorities.map((item, index) => (

                        <div
                            key={index}
                            className="border border-slate-800 rounded-xl p-5"
                        >

                            <div className="flex justify-between items-center">

                                <h3 className="text-white font-semibold">

                                    {item.skill}

                                </h3>

                                <span
                                    className={`px-3 py-1 rounded-full text-sm
                                    ${
                                        item.priority === "High"
                                            ? "bg-red-500/20 text-red-400"
                                            : item.priority === "Medium"
                                            ? "bg-yellow-500/20 text-yellow-400"
                                            : "bg-green-500/20 text-green-400"
                                    }`}
                                >

                                    {item.priority}

                                </span>

                            </div>

                            <p className="text-slate-400 mt-4">

                                {item.reason}

                            </p>

                        </div>

                    ))}

                </div>

            </div>

            {/* Summary */}

            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                <h2 className="text-2xl font-bold text-white">

                    AI Summary

                </h2>

                <p className="text-slate-300 leading-8 mt-5">

                    {data.summary}

                </p>

            </div>

        </div>

    );

}