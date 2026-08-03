import { useEffect, useState } from "react";
import { CheckCircle2, Clock } from "lucide-react";
import { getLearningRoadmap } from "../../api/services/learningRoadmapApi";

export default function LearningRoadmapTab({ jobDocumentId }) {

    const [data, setData] = useState(() => {

        const cached = sessionStorage.getItem(
            `roadmap-${jobDocumentId}`
        );

        return cached ? JSON.parse(cached) : null;

    });

    const [loading, setLoading] = useState(!data);
    const [error, setError] = useState("");

    useEffect(() => {

        if (data) return;

        fetchRoadmap();

        // eslint-disable-next-line react-hooks/exhaustive-deps

    }, [jobDocumentId]);

    async function fetchRoadmap() {

        try {

            setLoading(true);
            setError("");

            const response = await getLearningRoadmap(jobDocumentId);

            setData(response);

            sessionStorage.setItem(
                `roadmap-${jobDocumentId}`,
                JSON.stringify(response)
            );

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to load learning roadmap."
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

                        Building your AI Learning Roadmap...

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

        <div className="space-y-8">

            {/* Overview */}

            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                <h2 className="text-3xl font-bold text-white">

                    Learning Roadmap

                </h2>

                <p className="text-slate-300 mt-5 leading-8">

                    {data.overview}

                </p>

                <div className="flex items-center gap-3 mt-6">

                    <Clock
                        className="text-indigo-400"
                        size={20}
                    />

                    <span className="text-indigo-400 font-semibold">

                        Total Duration: {data.total_duration}

                    </span>

                </div>

            </div>

            {/* Timeline */}

            <div className="relative border-l-2 border-indigo-600 ml-5">

                {data.roadmap.map((step, index) => (

                    <div
                        key={index}
                        className="relative mb-10 pl-10"
                    >

                        <div className="absolute -left-3.25 top-1 w-6 h-6 rounded-full bg-indigo-600 border-4 border-slate-950"></div>

                        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-6">

                            <div className="flex justify-between items-center">

                                <h3 className="text-xl font-bold text-white">

                                    {step.title}

                                </h3>

                                <span className="text-indigo-400 text-sm">

                                    {step.duration}

                                </span>

                            </div>

                            <div className="mt-5">

                                <h4 className="text-white font-semibold mb-3">

                                    Topics

                                </h4>

                                <div className="flex flex-wrap gap-3">

                                    {step.topics.map((topic) => (

                                        <span
                                            key={topic}
                                            className="px-4 py-2 rounded-full bg-indigo-600/20 text-indigo-300"
                                        >

                                            {topic}

                                        </span>

                                    ))}

                                </div>

                            </div>

                            <div className="mt-6">

                                <h4 className="text-white font-semibold">

                                    Expected Outcome

                                </h4>

                                <p className="text-slate-300 mt-2">

                                    {step.outcome}

                                </p>

                            </div>

                        </div>

                    </div>

                ))}

            </div>

            {/* Final Goal */}

            <div className="bg-green-500/10 border border-green-500 rounded-2xl p-8">

                <div className="flex items-center gap-3">

                    <CheckCircle2
                        className="text-green-400"
                        size={28}
                    />

                    <h2 className="text-2xl font-bold text-green-400">

                        Final Goal

                    </h2>

                </div>

                <p className="text-slate-300 mt-5 leading-8">

                    {data.final_goal}

                </p>

            </div>

        </div>

    );

}