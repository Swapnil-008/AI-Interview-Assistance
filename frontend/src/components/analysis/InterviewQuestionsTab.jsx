import { useEffect, useState } from "react";
import { getInterviewQuestions } from "../../api/services/interviewApi";

export default function InterviewQuestionsTab({ jobDocumentId }) {

    const [data, setData] = useState(() => {

        const cached = sessionStorage.getItem(
            `interview-${jobDocumentId}`
        );

        return cached ? JSON.parse(cached) : null;

    });

    const [loading, setLoading] = useState(!data);
    const [error, setError] = useState("");

    useEffect(() => {

        if (data) return;

        fetchQuestions();

        // eslint-disable-next-line react-hooks/exhaustive-deps

    }, [jobDocumentId]);

    async function fetchQuestions() {

        try {

            setLoading(true);
            setError("");

            const response = await getInterviewQuestions(
                jobDocumentId
            );

            setData(response);

            sessionStorage.setItem(
                `interview-${jobDocumentId}`,
                JSON.stringify(response)
            );

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to load interview questions."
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

                        Generating Interview Questions...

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

            <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

                <h2 className="text-2xl font-bold text-white">

                    Interview Summary

                </h2>

                <p className="text-slate-300 mt-5 leading-8">

                    {data.interview_summary}

                </p>

            </div>

            {data.sections.map((section, index) => (

                <div
                    key={index}
                    className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8"
                >

                    <h2 className="text-2xl font-bold text-indigo-400">

                        {section.title}

                    </h2>

                    <div className="space-y-6 mt-8">

                        {section.questions.map((question, i) => (

                            <div
                                key={i}
                                className="border border-slate-800 rounded-xl p-5"
                            >

                                <div className="flex justify-between items-start">

                                    <h3 className="text-white font-semibold">

                                        Q{i + 1}. {question.question}

                                    </h3>

                                    <span
                                        className={`px-3 py-1 rounded-full text-sm
                                        ${
                                            question.difficulty === "Easy"
                                                ? "bg-green-500/20 text-green-400"
                                                : question.difficulty === "Medium"
                                                ? "bg-yellow-500/20 text-yellow-400"
                                                : "bg-red-500/20 text-red-400"
                                        }`}
                                    >

                                        {question.difficulty}

                                    </span>

                                </div>

                                <p className="text-slate-400 mt-4">

                                    {question.reason}

                                </p>

                            </div>

                        ))}

                    </div>

                </div>

            ))}

        </div>

    );

}