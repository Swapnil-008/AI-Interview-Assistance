export default function SummaryCard({
    summary,
}) {

    return (

        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8 mt-8">

            <h2 className="text-2xl font-bold text-white">

                AI Summary

            </h2>

            <p className="text-slate-300 leading-8 mt-5">

                {summary}

            </p>

        </div>

    );

}
