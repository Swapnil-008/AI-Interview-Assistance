export default function RecommendationCard({ evaluation }) {

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8">

            <p className="text-slate-400">

                Recommendation

            </p>

            <h2 className="text-3xl text-green-400 font-bold mt-5">

                {evaluation.recommendation}

            </h2>

            <p className="text-slate-400 mt-4">

                Confidence

            </p>

            <h3 className="text-2xl text-white mt-2">

                {evaluation.confidence}%

            </h3>

        </div>

    );

}