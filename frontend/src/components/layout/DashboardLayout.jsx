import Sidebar from "./Sidebar";
import Navbar from "./Navbar";

export default function DashboardLayout({ children }) {
    return (
        <div className="flex h-screen bg-linear-to-br from-slate-950 via-slate-900 to-indigo-950">

            <Sidebar />

            <div className="flex-1 flex flex-col overflow-hidden">

                <Navbar />

                <main className="flex-1 overflow-y-auto px-10 py-8">

                    {children}

                </main>

            </div>

        </div>
    );
}