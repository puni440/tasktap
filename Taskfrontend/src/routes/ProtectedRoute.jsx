import { Navigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const ProtectedRoute = ({ children, allowedRoles }) => {
  const { role, loading } = useAuth();

  // Wait until auth loads
  if (loading) {
    return <div className="text-center mt-10">Loading...</div>;
  }

  // Not logged in
  if (!role) {
    return <Navigate to="/login" replace />;
  }

  // Role restriction check
  if (allowedRoles && !allowedRoles.includes(role)) {
    return <Navigate to="/unauthorized" replace />;
  }

  return children;
};

export default ProtectedRoute;
