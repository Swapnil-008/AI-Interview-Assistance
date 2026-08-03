import { Link } from "react-router-dom";

export default function Header() {
  return (
    <header className="w-full fixed top-0 left-0 z-50 backdrop-blur-lg bg-slate-900/70 border-b border-slate-700">

      <div className="max-w-7xl mx-auto h-20 px-8 flex justify-between items-center">

        <h1 className="text-3xl font-bold text-white">
          AI Recruit
        </h1>

        <div className="flex gap-4">

          <Link
            to="/login"
            className="px-5 py-2 rounded-xl border border-slate-500 text-white hover:bg-slate-800 transition"
          >
            Login
          </Link>

          <Link
            to="/register"
            className="px-5 py-2 rounded-xl bg-indigo-600 hover:bg-indigo-700 text-white transition"
          >
            Sign Up
          </Link>

        </div>

      </div>

    </header>
  );
}