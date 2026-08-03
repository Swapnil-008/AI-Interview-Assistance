import { Link } from "react-router-dom";

export default function WelcomeSection() {

    return (

        <div className="mb-10">

            <h1 className="text-4xl font-bold text-white">

                Welcome back 👋

            </h1>

            <p className="text-slate-400 mt-3 text-lg">

                Your AI recruitment workspace is ready.

            </p>

            <div className="flex gap-4 mt-8">

                <Link
                    to="/resume"
                    className="px-6 py-3 bg-indigo-600 rounded-xl text-white hover:bg-indigo-700 transition"
                >
                    Upload Resume
                </Link>

                <Link
                    to="/jobs"
                    className="px-6 py-3 border border-slate-700 rounded-xl text-white hover:bg-slate-800 transition"
                >
                    Upload Job
                </Link>

            </div>

        </div>

    );

}