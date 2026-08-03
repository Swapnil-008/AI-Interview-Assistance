import { Link } from "react-router-dom";

import Header from "../../components/home/Header";
import FeatureCard from "../../components/home/FeatureCard";

export default function Home() {
    return (

        <div className="min-h-screen bg-linear-to-br from-slate-950 via-slate-900 to-indigo-950">

            <Header />

            <section className="max-w-7xl mx-auto pt-40 px-6">

                <div className="text-center">

                    <h1 className="text-6xl font-extrabold text-white">

                        AI Recruitment Platform

                    </h1>

                    <p className="text-slate-300 mt-8 text-xl max-w-3xl mx-auto leading-9">

                        One platform for Students and HR to upload resumes,
                        interview notes and Job Descriptions while AI matches
                        candidates automatically and provides an intelligent
                        recruitment assistant.

                    </p>

                    <div className="flex justify-center gap-6 mt-10">

                        <Link
                            to="/register"
                            className="px-8 py-4 bg-indigo-600 rounded-xl text-white font-semibold hover:bg-indigo-700 transition"
                        >
                            Get Started
                        </Link>

                        <Link
                            to="/login"
                            className="px-8 py-4 border border-slate-500 rounded-xl text-white hover:bg-slate-800 transition"
                        >
                            Login
                        </Link>

                    </div>

                </div>

                <div className="grid md:grid-cols-3 gap-8 mt-28">

                    <FeatureCard
                        emoji="📄"
                        title="Resume Analysis"
                        description="Upload resumes and receive AI-powered suggestions to improve ATS score, skills, and interview readiness."
                    />

                    <FeatureCard
                        emoji="🤖"
                        title="Interview Assistant"
                        description="Upload interview notes and chat with AI to revise concepts, practice questions, and improve confidence."
                    />

                    <FeatureCard
                        emoji="🎯"
                        title="AI Job Matching"
                        description="Automatically match resumes with uploaded Job Descriptions using vector search and semantic similarity."
                    />

                </div>

            </section>

        </div>

    );
}