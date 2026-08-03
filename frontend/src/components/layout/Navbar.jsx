import { Bell } from "lucide-react";
import  useAuth  from "../../hooks/useAuth.js";

export default function Navbar() {
    const { user } = useAuth();

    return (
        <header className="h-20 border-b border-slate-800 bg-slate-950/40 backdrop-blur-md flex items-center justify-between px-8">

            {/* Left Section */}
            <div>

                <h2 className="text-3xl font-bold text-white">
                    Dashboard
                </h2>

                <p className="text-slate-400 mt-1">
                    Manage your AI recruitment workspace.
                </p>

            </div>

            {/* Right Section */}
            <div className="flex items-center gap-6">

                <button className="relative p-3 rounded-xl hover:bg-slate-800 transition">

                    <Bell
                        size={22}
                        className="text-slate-300"
                    />

                    <span className="absolute top-2 right-2 w-2 h-2 rounded-full bg-red-500"></span>

                </button>

                <div className="flex items-center gap-3">

                    <div className="w-11 h-11 rounded-full bg-indigo-600 flex items-center justify-center text-white font-bold text-lg">

                        {user?.name?.charAt(0).toUpperCase() || "S"}

                    </div>

                    <div className="hidden md:block">

                        <p className="text-white font-medium">

                            {user?.name || "Swapnil"}

                        </p>

                        <p className="text-slate-400 text-sm">

                                {user?.role || "Candidate"}

                            </p>

                    </div>

                </div>

            </div>

        </header>
    );
}