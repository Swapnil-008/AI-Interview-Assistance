import { useRef, useState } from "react";
import { UploadCloud, FileText } from "lucide-react";
import { uploadResume } from "../../api/services/resumeApi";

export default function UploadResumeCard() {
    const fileInputRef = useRef(null);

    const [selectedFile, setSelectedFile] = useState(null);
    const [error, setError] = useState("");
    const [loading, setLoading] = useState(false);
    const [success, setSuccess] = useState(false);
    const handleFileChange = (e) => {
        const file = e.target.files[0];

        if (!file) return;

        setError("");

        if (file.type !== "application/pdf") {
            setError("Only PDF files are allowed.");
            return;
        }

        if (file.size > 5 * 1024 * 1024) {
            setError("File size must be less than 5 MB.");
            return;
        }

        setSelectedFile(file);
    };
    const handleUpload = async () => {
        if (!selectedFile) {
            setError("Please select a PDF.");
            return;
        }

        try {
            setLoading(true);
            setError("");

            const formData = new FormData();
            formData.append("resume", selectedFile);

            await uploadResume(formData);

            setSuccess(true);

        } catch (err) {

            setError(
                err?.response?.data?.detail ||
                "Failed to upload resume."
            );

        } finally {
            setLoading(false);
        }
    };

    return (
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-10">

            <div className="flex flex-col items-center text-center">

                <UploadCloud
                    size={60}
                    className="text-indigo-500"
                />

                <h2 className="text-2xl font-bold text-white mt-6">
                    Upload Resume
                </h2>

                <p className="text-slate-400 mt-3">
                    Upload your latest resume in PDF format.
                </p>

                <input
                    type="file"
                    accept=".pdf"
                    ref={fileInputRef}
                    className="hidden"
                    onChange={handleFileChange}
                />

                {/* Buttons */}
                <div className="flex gap-4 mt-8">

                    <button
                        onClick={() => fileInputRef.current.click()}
                        className="px-8 py-3 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white transition"
                    >
                        Choose PDF
                    </button>

                    <button
                        onClick={handleUpload}
                        disabled={loading}
                        className="px-8 py-3 rounded-xl border border-slate-700 text-white hover:bg-slate-800 transition disabled:opacity-50 disabled:cursor-not-allowed"
                    >
                        {loading ? "Uploading..." : "Upload"}
                    </button>

                </div>

                <p className="text-slate-500 text-sm mt-5">
                    Maximum size: 5 MB
                </p>

                {/* Selected File */}
                {selectedFile && (
                    <div className="mt-8 w-full max-w-lg bg-slate-950 border border-slate-800 rounded-xl p-4 flex items-center gap-4">

                        <FileText
                            className="text-indigo-500"
                            size={32}
                        />

                        <div className="text-left flex-1">

                            <p className="text-white font-medium truncate">
                                {selectedFile.name}
                            </p>

                            <p className="text-slate-400 text-sm">
                                {(selectedFile.size / 1024 / 1024).toFixed(2)} MB
                            </p>

                        </div>

                    </div>
                )}

                {/* Error */}
                {error && (
                    <p className="mt-5 text-red-500 font-medium">
                        {error}
                    </p>
                )}

                {/* Success */}
                {success && (
                    <p className="mt-5 text-green-500 font-medium">
                        ✅ Resume uploaded successfully!
                    </p>
                )}

            </div>

        </div>
    );
}