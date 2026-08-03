import { Link } from "react-router-dom";
import { Sparkles } from "lucide-react";

export default function HeroSection() {
    return (
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-10 mb-10">

            <div className="flex items-center gap-3">

                <Sparkles className="text-indigo-400" size={30} />

                <p className="text-indigo-400 font-semibold">

                    AI Recruitment Platform

                </p>

            </div>

            <h1 className="text-5xl font-bold text-white mt-6">

                Welcome back 👋

            </h1>

            <p className="text-slate-400 text-lg mt-5 max-w-3xl">

                Upload your resume, analyze job descriptions,
                receive AI-powered interview questions,
                identify skill gaps and generate personalized
                learning roadmaps—all in one place.

            </p>

            <div className="flex gap-4 mt-10">

                <Link
                    to="/resume"
                    className="px-6 py-3 rounded-xl bg-indigo-600 text-white hover:bg-indigo-700 transition"
                >
                    Upload Resume
                </Link>

                <Link
                    to="/jobs"
                    className="px-6 py-3 rounded-xl border border-slate-700 text-white hover:bg-slate-800 transition"
                >
                    Upload Job
                </Link>

                <Link
                    to="/matching/jobs"
                    className="px-6 py-3 rounded-xl border border-slate-700 text-white hover:bg-slate-800 transition"
                >
                    View Analysis
                </Link>

            </div>

        </div>
    );
}