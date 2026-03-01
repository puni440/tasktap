import { Link, useLocation } from "react-router-dom";
import { useAuth } from "../context/AuthContext";

const Sidebar = () => {
    const { role } = useAuth();
    const location = useLocation();

    const isActive = (path) =>
        location.pathname === path
            ? "bg-blue-600 text-white"
            : "text-gray-700 hover:bg-gray-200";

    return (
        <aside className="w-65 bg-white shadow-md  p-5 relative">

            <nav className="space-y-3">

                <Link
                    to="/dashboard"
                    className={`block px-4 py-2 rounded ${isActive("/dashboard")}`}
                >
                    Overview
                </Link>

                <Link
                    to="/tasks"
                    className={`block px-4 py-2 rounded ${isActive("/tasks")}`}
                >
                    Your Tasks
                </Link>

                {/* POSTER only */}
                {role === "POSTER" && (
                    <Link
                        to="/tasks/create"
                        className={`block px-4 py-2 rounded ${isActive("/tasks/create")}`}
                    >
                        Create Task
                    </Link>
                )}

                {/* WORKER only */}
                {role === "POSTER" && (
                    <Link
                        to="/my-applications"
                        className={`block px-4 py-2 rounded ${isActive("/my-applications")}`}
                    >
                        My Applications
                    </Link>
                )}
                <Link
                    to="/my-applications"
                    className={`block px-4 py-2 rounded `}
                >
                    Settings
                </Link>
             
                <div className="mt-10 text-sm text-gray-500 absolute bottom-5 left-5">
                    &copy; 2026 TaskTap is a student project. All rights reserved.
                </div>


            </nav>

        </aside>
    );
};

export default Sidebar;
