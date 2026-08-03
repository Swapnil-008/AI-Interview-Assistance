import { useEffect, useState } from "react";

import DashboardLayout from "../../components/layout/DashboardLayout";
import MatchingCard from "../../components/matching/MatchingCard";

import { getMatchingCandidates } from "../../api/services/matchingApi";

export default function MatchingCandidates() {

    const [matches, setMatches] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState("");

    useEffect(() => {

        fetchMatchingCandidates();

    }, []);

    async function fetchMatchingCandidates() {

        try {

            setLoading(true);
            setError("");

            const response = await getMatchingCandidates();

            setMatches(response.results || []);

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Unable to fetch matching candidates."
            );

        } finally {

            setLoading(false);

        }

    }

    if (loading) {

        return (

            <DashboardLayout>

                <div className="flex justify-center items-center h-[70vh]">

                    <div className="text-center">

                        <div className="w-12 h-12 border-4 border-indigo-600 border-t-transparent rounded-full animate-spin mx-auto"></div>

                        <p className="text-slate-400 mt-5">

                            Finding matching candidates...

                        </p>

                    </div>

                </div>

            </DashboardLayout>

        );

    }

    if (error) {

        return (

            <DashboardLayout>

                <div className="bg-red-500/10 border border-red-500 rounded-2xl p-6">

                    <p className="text-red-400">

                        {error}

                    </p>

                </div>

            </DashboardLayout>

        );

    }

    return (

        <DashboardLayout>

            <div className="mb-10">

                <h1 className="text-4xl font-bold text-white">

                    Matching Candidates

                </h1>

                <p className="text-slate-400 mt-3">

                    AI found the best matching candidates.

                </p>

            </div>

            {matches.length === 0 ? (

                <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-10 text-center">

                    <p className="text-slate-400">

                        No matching candidates found.

                    </p>

                </div>

            ) : (

                <div className="grid lg:grid-cols-2 gap-6">

                    {matches.map((match) => (

                        <MatchingCard
                            key={match.document_id}
                            match={match}
                        />

                    ))}

                </div>

            )}

        </DashboardLayout>

    );

}