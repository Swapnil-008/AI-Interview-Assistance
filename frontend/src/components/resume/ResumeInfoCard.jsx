import { FileText } from "lucide-react";

export default function ResumeInfoCard() {
    return (
        <div className="bg-slate-900/60 border border-slate-800 rounded-2xl p-8">

            <div className="flex justify-between items-center">

                <div className="flex items-center gap-4">

                    <FileText
                        className="text-indigo-500"
                        size={35}
                    />

                    <div>

                        <h3 className="text-white text-lg font-semibold">

                            Swapnil_Resume.pdf

                        </h3>

                        <p className="text-slate-400">

                            Uploaded Today

                        </p>

                    </div>

                </div>

                <button className="border border-slate-700 px-5 py-2 rounded-xl text-white hover:bg-slate-800 transition">

                    Replace Resume

                </button>

            </div>

        </div>
    );
}