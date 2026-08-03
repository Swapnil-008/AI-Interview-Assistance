import { useRef, useState } from "react";
import { UploadCloud } from "lucide-react";

import { uploadDocument } from "../../api/services/uploadApi";
import SelectedFileCard from "./SelectedFileCard";
import UploadProgress from "./UploadProgress";

export default function DocumentUploadCard({
    title,
    description,
    documentType,
    onUploadSuccess,
}) {
    const fileInputRef = useRef(null);

    const [selectedFile, setSelectedFile] = useState(null);
    const [loading, setLoading] = useState(false);
    const [successMessage, setSuccessMessage] = useState("");
    const [error, setError] = useState("");
    const [dragActive, setDragActive] = useState(false);

    const validateFile = (file) => {
        if (!file) return false;

        if (file.type !== "application/pdf") {
            setError("Only PDF files are allowed.");
            return false;
        }

        if (file.size > 5 * 1024 * 1024) {
            setError("Maximum file size is 5 MB.");
            return false;
        }

        return true;
    };

    const handleFileSelection = (file) => {
        setError("");
        setSuccessMessage("");

        if (!validateFile(file)) return;

        setSelectedFile(file);
    };

    const handleInputChange = (e) => {
        const file = e.target.files[0];
        handleFileSelection(file);
    };

    const handleDrop = (e) => {
        e.preventDefault();

        setDragActive(false);

        const file = e.dataTransfer.files[0];

        handleFileSelection(file);
    };

    const handleUpload = async () => {
        if (!selectedFile) {
            setError("Please choose a PDF first.");
            return;
        }

        try {
            setLoading(true);
            setError("");

            const response = await uploadDocument(
                selectedFile,
                documentType
            );

            setSuccessMessage(response.message);

            if (onUploadSuccess) {
                onUploadSuccess(response);
            }

            setSelectedFile(null);

        } catch (err) {

            setError(
                err.response?.data?.detail ||
                "Failed to upload document."
            );

        } finally {

            setLoading(false);

        }
    };

    return (
        <div className="bg-slate-900/60 backdrop-blur-md border border-slate-800 rounded-2xl p-8">

            <div
                onDragOver={(e) => {
                    e.preventDefault();
                    setDragActive(true);
                }}
                onDragLeave={() => setDragActive(false)}
                onDrop={handleDrop}
                className={`border-2 border-dashed rounded-2xl p-10 transition-all duration-300
                ${
                    dragActive
                        ? "border-indigo-500 bg-slate-800/40"
                        : "border-slate-700"
                }`}
            >

                <div className="flex flex-col items-center">

                    <UploadCloud
                        size={60}
                        className="text-indigo-500"
                    />

                    <h2 className="text-3xl font-bold text-white mt-6">

                        {title}

                    </h2>

                    <p className="text-slate-400 mt-4 text-center max-w-xl">

                        {description}

                    </p>

                    <input
                        ref={fileInputRef}
                        type="file"
                        accept=".pdf"
                        className="hidden"
                        onChange={handleInputChange}
                    />

                    <div className="flex gap-4 mt-8">

                        <button
                            onClick={() => fileInputRef.current.click()}
                            className="px-6 py-3 bg-indigo-600 rounded-xl text-white hover:bg-indigo-700 transition"
                        >
                            Choose PDF
                        </button>

                        <button
                            onClick={handleUpload}
                            disabled={loading || !selectedFile}
                            className="px-6 py-3 border border-slate-700 rounded-xl text-white hover:bg-slate-800 transition disabled:opacity-50 disabled:cursor-not-allowed"
                        >
                            Upload
                        </button>

                    </div>

                    <p className="text-slate-500 text-sm mt-5">

                        Drag & Drop supported • PDF only • Max 5 MB

                    </p>

                </div>

            </div>

            {selectedFile && (
                <SelectedFileCard file={selectedFile} />
            )}

            {loading && (
                <UploadProgress />
            )}

            {successMessage && (
                <div className="mt-6 rounded-xl border border-green-700 bg-green-900/20 p-4">

                    <p className="text-green-400">

                        {successMessage}

                    </p>

                </div>
            )}

            {error && (
                <div className="mt-6 rounded-xl border border-red-700 bg-red-900/20 p-4">

                    <p className="text-red-400">

                        {error}

                    </p>

                </div>
            )}

        </div>
    );
}