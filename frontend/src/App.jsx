import { Routes, Route } from "react-router-dom";

import Home from "./pages/home/Home";
import Dashboard from "./pages/dashboard/Dashboard";

import Login from "./pages/auth/Login";
import Register from "./pages/auth/Register";
import ForgotPassword from "./pages/auth/ForgotPassword";
import Profile from "./pages/profile/Profile";

import Resume from "./pages/resume/Resume";
import JobUpload from "./pages/jobs/JobUpload";

import MatchingJobs from "./pages/matching/MatchingJobs";
import MatchingCandidates from "./pages/matching/MatchingCandidates";

import Analysis from "./pages/analysis/Analysis";

import ProtectedRoute from "./routes/ProtectedRoute";

export default function App() {
  return (
    <Routes>
      {/* Public Routes */}

      <Route path="/" element={<Home />} />

      <Route path="/login" element={<Login />} />

      <Route path="/register" element={<Register />} />

      <Route path="/forgot-password" element={<ForgotPassword />} />

      {/* Protected Routes */}

      <Route
        path="/dashboard"
        element={
          <ProtectedRoute>
            <Dashboard />
          </ProtectedRoute>
        }
      />

      <Route
        path="/resume"
        element={
          <ProtectedRoute>
            <Resume />
          </ProtectedRoute>
        }
      />

      <Route
        path="/jobs"
        element={
          <ProtectedRoute>
            <JobUpload />
          </ProtectedRoute>
        }
      />

      <Route
        path="/matching/jobs"
        element={
          <ProtectedRoute>
            <MatchingJobs />
          </ProtectedRoute>
        }
      />

      <Route
        path="/matching/candidates"
        element={
          <ProtectedRoute>
            <MatchingCandidates />
          </ProtectedRoute>
        }
      />

      <Route
        path="/analysis/:jobDocumentId"
        element={
          <ProtectedRoute>
            <Analysis />
          </ProtectedRoute>
        }
      />

      <Route
        path="/profile"
        element={
          <ProtectedRoute>
            <Profile />
          </ProtectedRoute>
        }
      />
    </Routes>
  );
}