import { useEffect, useState } from "react";
import { getResumeSuggestions } from "../../api/services/resumeApi";

export default function ResumeSuggestionsTab({ jobDocumentId }) {
    const [data, setData] = useState(() => {
        const cached = sessionStorage.getItem(
            `resume-${jobDocumentId}`
        );

        return cached ? JSON.parse(cached) : null;
    });

    const [loading, setLoading] = useState(!data);
    const [error, setError] = useState("");

    useEffect(() => {
        if (data) return;

        fetchSuggestions();

        // eslint-disable-next-line react-hooks/exhaustive-deps
    }, [jobDocumentId]);

    async function fetchSuggestions() {
        try {
            setLoading(true);
            setError("");

            const response = await getResumeSuggestions(jobDocumentId);

            setData(response);

            sessionStorage.setItem(
                `resume-${jobDocumentId}`,
                JSON.stringify(response)
            );
        } catch (err) {
            setError(
                err.response?.data?.detail ||
                "Unable to load resume suggestions."
            );
        } finally {
            setLoading(false);
        }
    }

    if (loading) {
        return (
            <div className="flex justify-center items-center py-20">
                <div className="text-center">
                    <div className="w-12 h-12 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin mx-auto"></div>

                    <p className="text-slate-400 mt-4">
                        Loading AI Resume Suggestions...
                    </p>
                </div>
            </div>
        );
    }

    if (error) {
        return (
            <div className="bg-red-500/10 border border-red-500 rounded-2xl p-6">
                <p className="text-red-400">{error}</p>
            </div>
        );
    }

    if (!data) {
        return (
            <div className="text-center text-slate-400 py-20">
                No resume suggestions available.
            </div>
        );
    }

    return (
        <div className="space-y-6">
            {/* Overall Feedback */}
            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">
                <h2 className="text-2xl font-bold text-white">
                    Overall Feedback
                </h2>

                <p className="text-slate-300 leading-8 mt-5">
                    {data.overall_feedback}
                </p>
            </div>

            {/* Improvements */}
            {data.improvements?.map((item, index) => (
                <div
                    key={index}
                    className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8"
                >
                    <div className="flex justify-between items-center">
                        <h3 className="text-xl font-semibold text-white">
                            {item.title}
                        </h3>

                        <span
                            className={`px-4 py-2 rounded-full text-sm font-medium ${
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

                    <p className="text-slate-300 leading-8 mt-5">
                        {item.description}
                    </p>
                </div>
            ))}
        </div>
    );
}