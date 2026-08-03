const tabs = [
    "Overall",
    "Resume Suggestions",
    "Interview Questions",
    "Skill Gap",
    "Learning Roadmap",
];

export default function AnalysisTabs({
    activeTab,
    setActiveTab,
}) {

    return (

        <div className="flex gap-3 mt-10 mb-8 overflow-x-auto">

            {tabs.map((tab) => (

                <button
                    key={tab}
                    onClick={() => setActiveTab(tab)}
                    className={`px-5 py-3 rounded-xl transition whitespace-nowrap
                    ${
                        activeTab === tab
                            ? "bg-indigo-600 text-white"
                            : "bg-slate-900/60 text-slate-300 border border-slate-800 hover:bg-slate-800"
                    }`}
                >
                    {tab}
                </button>

            ))}

        </div>

    );

}