import { useNavigate } from "react-router-dom";

export default function MatchingCard({ match }) {

    const navigate = useNavigate();

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-6">

            <h2 className="text-white text-xl font-semibold">

                {match.file_name}

            </h2>

            <div className="grid grid-cols-2 gap-4 mt-6">

                <Stat
                    title="Match Score"
                    value={`${Math.round(match.score * 100)}%`}
                />

                <Stat
                    title="Coverage"
                    value={`${Math.round(match.resume_coverage * 100)}%`}
                />

                <Stat
                    title="Best Similarity"
                    value={`${Math.round(match.best_similarity * 100)}%`}
                />

                <Stat
                    title="Average"
                    value={`${Math.round(match.average_similarity * 100)}%`}
                />

            </div>

            <button
                onClick={() =>
                    navigate(
                        `/analysis/${match.document_id}`
                    )
                }
                className="mt-8 w-full bg-indigo-600 py-3 rounded-xl hover:bg-indigo-700"
            >

                Analyze Candidate

            </button>

        </div>

    );

}

function Stat({ title, value }) {

    return (

        <div>

            <p className="text-slate-400 text-sm">

                {title}

            </p>

            <h2 className="text-white text-xl font-bold">

                {value}

            </h2>

        </div>

    );

}