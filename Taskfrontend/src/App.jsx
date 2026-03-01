import { Routes, Route, Navigate } from "react-router-dom";

import Login from "./auth/Login";
import Register from "./auth/Register";
import NotFound from "./pages/NotFound";
import VerifyOtp from "./auth/VerifyOTP";

import ProtectedRoute from "./routes/ProtectedRoute";
import Unauthorized from "./pages/Unauthorized";
import Dashboard from "./pages/Dashboard";

import DashboardLayout from "./layout/DashboardLayout";
import CreateTask from "./pages/CreateTask";
import TaskList from "./pages/TaskList";
import TaskApplications from "./pages/TaskApplications";

function App() {
  return (
    <Routes>

      {/* Public Routes */}
      <Route path="/login" element={<Login />} />
      <Route path="/register" element={<Register />} />
      <Route path="/verify-otp" element={<VerifyOtp />} />

      {/* Protected Routes */}
      <Route
        element={
          <ProtectedRoute allowedRoles={["WORKER", "POSTER"]}>
            <DashboardLayout />
          </ProtectedRoute>
        }
      >
        <Route path="/dashboard" element={<Dashboard />} />
        <Route path="/tasks" element={<TaskList />} />
        <Route
          path="/tasks/create"
          element={
            <ProtectedRoute allowedRoles={["POSTER"]}>
              <CreateTask />
            </ProtectedRoute>
          }
        />
        <Route
          path="/tasks/:taskId/applications"
          element={
            <ProtectedRoute allowedRoles={["POSTER"]}>
              <TaskApplications />
            </ProtectedRoute>
          }
        />

      </Route>

      <Route path="/unauthorized" element={<Unauthorized />} />

      {/* Default Redirect */}
      <Route path="/" element={<Navigate to="/login" replace />} />

      {/* 404 - MUST BE LAST */}
      <Route path="*" element={<NotFound />} />

    </Routes>

  );
}

export default App;
