import { useNavigate } from "react-router-dom";

import DashboardLayout from "../../components/layout/DashboardLayout";
import useAuth from "../../hooks/useAuth.js";

export default function Profile() {
  const navigate = useNavigate();
  const { user, logout } = useAuth();

  const handleLogout = async () => {
    await logout();
    navigate("/login", { replace: true });
  };

  return (
    <DashboardLayout>
      <div className="max-w-3xl space-y-6">
        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-8">
          <h1 className="text-4xl font-bold text-white">Profile</h1>
          <p className="text-slate-400 mt-3">
            Your account details and session status.
          </p>
        </div>

        <div className="bg-slate-900/60 border border-slate-800 rounded-3xl p-8 space-y-4">
          <ProfileRow label="Name" value={user?.name || "-"} />
          <ProfileRow label="Email" value={user?.email || "-"} />
          <ProfileRow label="Phone" value={user?.phone || "-"} />
          <ProfileRow label="Role" value={user?.role || "-"} />
          <ProfileRow label="Date of Birth" value={user?.dob || "-"} />

          <div className="pt-4 flex gap-3">
            <button
              onClick={() => navigate("/dashboard")}
              className="px-5 py-3 rounded-xl bg-indigo-600 text-white hover:bg-indigo-700 transition"
            >
              Back to Dashboard
            </button>

            <button
              onClick={handleLogout}
              className="px-5 py-3 rounded-xl border border-red-500 text-red-300 hover:bg-red-500 hover:text-white transition"
            >
              Logout
            </button>
          </div>
        </div>
      </div>
    </DashboardLayout>
  );
}

function ProfileRow({ label, value }) {
  return (
    <div className="flex flex-col gap-1 border-b border-slate-800 pb-3 last:border-b-0 last:pb-0">
      <span className="text-sm uppercase tracking-[0.2em] text-slate-500">
        {label}
      </span>
      <span className="text-lg text-white">{value}</span>
    </div>
  );
}