import { NavLink, useNavigate } from "react-router-dom";
import {
    LayoutDashboard,
    FileText,
    Briefcase,
    BrainCircuit,
    User,
    LogOut,
} from "lucide-react";

import useAuth from "../../hooks/useAuth.js";

const navItems = [
    {
        name: "Dashboard",
        path: "/dashboard",
        icon: LayoutDashboard,
    },
    {
        name: "Resume",
        path: "/resume",
        icon: FileText,
    },
    {
        name: "Jobs",
        path: "/jobs",
        icon: Briefcase,
    },
    {
        name: "AI Analysis",
        path: "/matching/jobs",
        icon: BrainCircuit,
    },
    {
        name: "Profile",
        path: "/profile",
        icon: User,
    },
];

export default function Sidebar() {
    const navigate = useNavigate();
    const { logout } = useAuth();

    const handleLogout = async () => {
        await logout();
        navigate("/login", { replace: true });
    };

    return (
        <aside className="w-64 bg-slate-950/70 backdrop-blur-xl border-r border-slate-800 flex flex-col">
            <div className="px-6 py-8 border-b border-slate-800">
                <h1 className="text-2xl font-bold text-white">AI Recruit</h1>
                <p className="text-slate-400 text-sm mt-1">Recruitment Platform</p>
            </div>

            <nav className="flex-1 px-4 py-6 space-y-2">
                {navItems.map((item) => {
                    const Icon = item.icon;

                    return (
                        <NavLink
                            key={item.name}
                            to={item.path}
                            className={({ isActive }) =>
                                `flex items-center gap-3 px-4 py-3 rounded-xl transition ${
                                    isActive
                                        ? "bg-indigo-600 text-white"
                                        : "text-slate-300 hover:bg-slate-800 hover:text-white"
                                }`
                            }
                        >
                            <Icon size={20} />
                            {item.name}
                        </NavLink>
                    );
                })}
            </nav>

            <div className="p-4 border-t border-slate-800">
                <button
                    onClick={handleLogout}
                    className="w-full flex items-center gap-3 px-4 py-3 rounded-xl text-slate-300 hover:bg-red-500 hover:text-white transition"
                >
                    <LogOut size={20} />
                    Logout
                </button>
            </div>
        </aside>
    );
}