import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";

import { useAuth } from "../../context/AuthContext";

export default function Login() {

    const navigate = useNavigate();
    const { login } = useAuth();

    const [loading, setLoading] = useState(false);

    const [formData, setFormData] = useState({
        email: "",
        password: "",
    });

    const handleChange = (e) => {
        setFormData({
            ...formData,
            [e.target.name]: e.target.value,
        });
    };

    const handleLogin = async (e) => {
        e.preventDefault();
        if (!formData.email.trim()) {
            return alert("Please enter your email.");
        }
        if (!formData.password.trim()) {
            return alert("Please enter your password.");
        }
        try {

            setLoading(true);
            await login(
                formData.email,
                formData.password
            );
            alert("Login successful");

            navigate("/dashboard");

        } catch (error) {

            const data = error.response?.data;

            if (data?.detail) {
                alert(data.detail);
            } else {
                alert("Login failed.");
            }

        } finally {

            setLoading(false);

        }
    };

    return (

        <div className="min-h-screen flex items-center justify-center bg-linear-to-br from-slate-950 via-slate-900 to-indigo-950">

            <div className="w-full max-w-md bg-slate-900 border border-slate-700 rounded-2xl shadow-xl p-8">

                <h1 className="text-3xl font-bold text-white text-center mb-8">
                    Welcome Back
                </h1>

                <form onSubmit={handleLogin} className="space-y-5">

                    <div>
                        <label className="text-gray-300 text-sm">
                            Email
                        </label>

                        <input
                            type="email"
                            name="email"
                            value={formData.email}
                            onChange={handleChange}
                            placeholder="Enter your email"
                            className="w-full mt-2 px-4 py-3 rounded-lg bg-slate-800 border border-slate-700 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
                        />
                    </div>

                    <div>
                        <label className="text-gray-300 text-sm">
                            Password
                        </label>

                        <input
                            type="password"
                            name="password"
                            value={formData.password}
                            onChange={handleChange}
                            placeholder="Enter your password"
                            className="w-full mt-2 px-4 py-3 rounded-lg bg-slate-800 border border-slate-700 text-white focus:outline-none focus:ring-2 focus:ring-indigo-500"
                        />
                    </div>

                    <button
                        type="submit"
                        disabled={loading}
                        className="w-full bg-indigo-600 hover:bg-indigo-700 transition rounded-lg py-3 text-white font-semibold"
                    >
                        {loading ? "Logging in..." : "Login"}
                    </button>

                </form>

                <div className="text-center mt-6">

                    <p className="text-gray-400">
                        Don't have an account?{" "}
                        <Link
                            to="/register"
                            className="text-indigo-400 hover:text-indigo-300"
                        >
                            Register
                        </Link>
                    </p>

                </div>

            </div>

        </div>

    );
}