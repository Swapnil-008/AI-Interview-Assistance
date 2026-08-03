import { FileText } from "lucide-react";

export default function SelectedFileCard({ file }) {

    if (!file) return null;

    return (

        <div className="mt-8 w-full bg-slate-950 border border-slate-800 rounded-xl p-4 flex items-center gap-4">

            <FileText
                className="text-indigo-500"
                size={32}
            />

            <div className="flex-1">

                <h3 className="text-white font-medium truncate">
                    {file.name}
                </h3>

                <p className="text-slate-400 text-sm">
                    {(file.size / 1024 / 1024).toFixed(2)} MB
                </p>

            </div>

        </div>

    );

}