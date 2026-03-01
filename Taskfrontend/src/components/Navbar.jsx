import { Link, useNavigate } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const Navbar = () => {
  const { role, logout } = useAuth();
  const navigate = useNavigate();

  const handleLogout = () => {
    logout();
    navigate("/login");
  };

  return (
    <nav className="bg-white shadow-md px-6 py-4 flex justify-between items-center">
      <h1 className="text-xl font-bold text-blue-600">
        TaskTap
      </h1>

      <div className="flex items-center gap-6">

        <Link to="/dashboard" className="hover:text-blue-600">
          Home
        </Link>

        {/* Visible to all */}
        <Link to="/tasks" className="hover:text-blue-600">
          Tasks
        </Link>

        {/* POSTER Only */}
        {role === "POSTER" && (
          <Link to="/tasks/create" className="hover:text-blue-600">
            Profile
          </Link>
        )}

        <button
          onClick={handleLogout}
          className="bg-red-500 text-white px-4 py-1 rounded hover:bg-red-600"
        >
          Logout
        </button>
      </div>
    </nav>
  );
};

export default Navbar;
