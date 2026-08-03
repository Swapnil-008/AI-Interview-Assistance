import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";

import {
  FaUser,
  FaEnvelope,
  FaPhone,
  FaLock,
  FaCalendarAlt,
  FaCheckCircle,
} from "react-icons/fa";

import {
  sendOtp,
  verifyOtp,
  registerUser,
} from "../../api/services/authApi";

export default function Register() {

  const navigate = useNavigate();

  const [loading, setLoading] = useState(false);

  const [otpSent, setOtpSent] = useState(false);

  const [verified, setVerified] = useState(false);

  const [otp, setOtp] = useState("");

  const [formData, setFormData] = useState({
    name: "",
    email: "",
    dob: "",
    phone: "",
    role: "CANDIDATE",
    password: "",
    confirmPassword: "",
  });

  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  const handleSendOtp = async () => {

    if (!formData.name.trim()) {
      return alert("Please enter your name.");
    }

    if (!formData.email.trim()) {
      return alert("Please enter your email.");
    }

    try {

      setLoading(true);

      const response = await sendOtp(formData.name, formData.email);

      // alert(response.data.message);

      setOtpSent(true);

    } catch (error) {

      alert(
        error.response?.data?.detail ||
        "Unable to send OTP."
      );

    } finally {

      setLoading(false);

    }

  };

  const handleVerifyOtp = async () => {

    if (!otp.trim()) {
      return alert("Please enter the OTP.");
    }

    try {

      setLoading(true);

      const response = await verifyOtp(
        formData.email,
        otp
      );

      // alert(response.data.message);

      setVerified(true);

    } catch (error) {

      alert(
        error.response?.data?.detail ||
        "OTP verification failed."
      );

    } finally {

      setLoading(false);

    }

  };

  const handleRegister = async () => {

    if (formData.password !== formData.confirmPassword)
    {
      return alert("Passwords do not match.");
    }
    try {
      setLoading(true);
      await registerUser({
        name: formData.name,
        email: formData.email,
        phone: formData.phone,
        dob: formData.dob,
        role: formData.role,
        password: formData.password,
      });
      alert("Registration Successful");
      navigate("/login");
    }
    catch (error)
    {
      const data = error.response?.data;
      if (data?.detail)
      {
        // Pydantic validation errors (422)
        if (Array.isArray(data.detail)) {
          alert(data.detail[0].msg);
        }
        // Normal HTTPException errors (400, 401, etc.)
        else {
          alert(data.detail);
        }
      } else {
        alert("Registration failed.");
      }

    } finally {
      setLoading(false);
    }

  };

  return (

    <div className="min-h-screen bg-linear-to-br from-slate-950 via-slate-900 to-indigo-950 flex justify-center items-center p-8">

      <div className="w-full max-w-xl bg-white/10 backdrop-blur-xl border border-white/10 rounded-3xl shadow-2xl p-10">

        <h1 className="text-4xl font-bold text-white text-center">
          Create Account
        </h1>

        <p className="text-slate-300 text-center mt-3">
          Join the AI Recruitment Platform
        </p>

        <div className="space-y-6 mt-10">

          {/* Name */}

          <div>

            <label className="text-slate-300 mb-2 block">
              Full Name
            </label>

            <div className="flex items-center bg-slate-800 rounded-xl px-4">

              <FaUser className="text-slate-400" />

              <input
                type="text"
                name="name"
                value={formData.name}
                onChange={handleChange}
                className="w-full bg-transparent p-4 outline-none text-white"
                placeholder="Enter your full name"
              />

            </div>

          </div>

          {/* Email */}

          <div>

            <label className="text-slate-300 mb-2 block">
              Email
            </label>

            <div className="flex items-center bg-slate-800 rounded-xl px-4">

              <FaEnvelope className="text-slate-400" />

              <input
                type="email"
                name="email"
                value={formData.email}
                onChange={handleChange}
                disabled={verified}
                className="w-full bg-transparent p-4 outline-none text-white disabled:opacity-70"
                placeholder="Enter your email"
              />

            </div>

          </div>

          {/* Verify Email */}

          {!otpSent && (

            <button
              onClick={handleSendOtp}
              disabled={loading}
              className="w-full bg-indigo-600 hover:bg-indigo-700 disabled:bg-indigo-400 text-white rounded-xl py-4 font-semibold transition"
            >
              {loading ? "Sending OTP..." : "Verify Email"}
            </button>

          )}

          {/* OTP */}

          {otpSent && !verified && (

            <>

              <div>

                <label className="text-green-400 font-semibold block mb-2">
                  OTP Sent Successfully
                </label>

                <input
                  value={otp}
                  onChange={(e) => setOtp(e.target.value)}
                  placeholder="Enter OTP"
                  className="w-full bg-slate-800 rounded-xl p-4 text-white outline-none"
                />

              </div>

              <button
                onClick={handleVerifyOtp}
                disabled={loading}
                className="w-full bg-green-600 hover:bg-green-700 disabled:bg-green-400 rounded-xl py-4 text-white font-semibold"
              >
                {loading ? "Verifying..." : "Verify OTP"}
              </button>

            </>

          )}
          {/* Remaining Form */}

          {verified && (

            <>

              <div className="flex items-center gap-2 text-green-400 font-semibold">

                <FaCheckCircle />

                Email Verified Successfully

              </div>

              {/* Date of Birth */}

              <div>

                <label className="text-slate-300 block mb-2">
                  Date of Birth
                </label>

                <div className="flex items-center bg-slate-800 rounded-xl px-4">

                  <FaCalendarAlt className="text-slate-400" />

                  <input
                    type="date"
                    name="dob"
                    value={formData.dob}
                    onChange={handleChange}
                    className="w-full bg-transparent p-4 text-white outline-none"
                  />

                </div>

              </div>

              {/* Phone */}

              <div>

                <label className="text-slate-300 block mb-2">
                  Phone Number
                </label>

                <div className="flex items-center bg-slate-800 rounded-xl px-4">

                  <FaPhone className="text-slate-400" />

                  <input
                    type="tel"
                    name="phone"
                    value={formData.phone}
                    onChange={handleChange}
                    className="w-full bg-transparent p-4 outline-none text-white"
                    placeholder="9876543210"
                  />

                </div>

              </div>

              {/* Role */}

              <div>

                <label className="text-slate-300 block mb-2">
                  Register As
                </label>

                <select
                  name="role"
                  value={formData.role}
                  onChange={handleChange}
                  className="w-full bg-slate-800 rounded-xl p-4 text-white outline-none"
                >

                  <option value="CANDIDATE">
                    CANDIDATE
                  </option>

                  <option value="HR">
                    HR
                  </option>

                </select>

              </div>

              {/* Password */}

              <div>

                <label className="text-slate-300 block mb-2">
                  Password
                </label>

                <div className="flex items-center bg-slate-800 rounded-xl px-4">

                  <FaLock className="text-slate-400" />

                  <input
                    type="password"
                    name="password"
                    value={formData.password}
                    onChange={handleChange}
                    className="w-full bg-transparent p-4 outline-none text-white"
                    placeholder="Create Password"
                  />

                </div>

              </div>

              {/* Confirm Password */}

              <div>

                <label className="text-slate-300 block mb-2">
                  Confirm Password
                </label>

                <div className="flex items-center bg-slate-800 rounded-xl px-4">

                  <FaLock className="text-slate-400" />

                  <input
                    type="password"
                    name="confirmPassword"
                    value={formData.confirmPassword}
                    onChange={handleChange}
                    className="w-full bg-transparent p-4 outline-none text-white"
                    placeholder="Confirm Password"
                  />

                </div>

              </div>

              {/* Register Button */}

              <button
                onClick={handleRegister}
                disabled={loading}
                className="w-full bg-indigo-600 hover:bg-indigo-700 disabled:bg-indigo-400 py-4 rounded-xl text-white font-semibold transition"
              >

                {loading
                  ? "Creating Account..."
                  : "Create Account"}

              </button>

            </>

          )}

          <p className="text-center text-slate-300">

            Already have an account?{" "}

            <Link
              to="/login"
              className="text-indigo-400 hover:text-indigo-300 font-medium"
            >
              Login
            </Link>

          </p>

        </div>

      </div>

    </div>

  );

}