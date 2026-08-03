export default function MatchScoreCard({ evaluation }) {

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8">

            <p className="text-slate-400">

                Match Score

            </p>

            <h1 className="text-6xl font-bold text-indigo-400 mt-4">

                {evaluation.match_score}%

            </h1>

            <div className="mt-6">

                <div className="w-full h-3 rounded-full bg-slate-800">

                    <div
                        className="bg-indigo-500 h-3 rounded-full"
                        style={{
                            width: `${evaluation.match_score}%`
                        }}
                    />

                </div>

            </div>

        </div>

    );

}