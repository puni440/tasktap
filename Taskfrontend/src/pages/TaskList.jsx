import { useEffect, useState } from "react";
import api from "../api/axios";
import { useAuth } from "../context/AuthContext";
import { Link } from "react-router-dom";

const TaskList = () => {
  const [tasks, setTasks] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  const { role } = useAuth();

  // Fetch tasks
  useEffect(() => {
    const fetchTasks = async () => {
      try {
        const response = await api.get("/task/list/");
        setTasks(response.data.tasks);
        console.log(response.data);
      } catch (err) {
        setError("Failed to load tasks");
      } finally {
        setLoading(false);
      }
    };

    fetchTasks();
  }, []);

  if (loading) {
    return <div className="text-center mt-10">Loading tasks...</div>;
  }

  if (error) {
    return <div className="text-center text-red-500 mt-10">{error}</div>;
  }

  if (tasks.length === 0) {
    return <div className="text-center mt-10">No tasks available</div>;
  }

  return (
    <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-6">
      {tasks.map((task) => (
        <div
          key={task.id}
          className="bg-white p-6 rounded shadow hover:shadow-lg transition"
        >
          {/* Title */}
          <div className="flex justify-between items-center">
            <h3 className="text-lg font-bold">{task.title}</h3>

            {task.is_urgent && (
              <span className="bg-red-500 text-white text-xs px-2 py-1 rounded">
                URGENT
              </span>
            )}
          </div>

          {/* Description */}
          <p className="text-gray-600 mt-2 line-clamp-3">
            {task.description}
          </p>

          {/* Budget */}
          <div className="mt-3 font-medium">
            {task.currency} {task.budget_amount} ({task.budget_type})
          </div>

          {/* Location */}
          <div className="text-sm text-gray-500 mt-1">
            {task.is_remote ? "Remote" : task.location}
          </div>




          {/* Status */}
          <div className="mt-3">
            <span
              className={`px-2 py-1 text-xs rounded ${task.status === "OPEN"
                ? "bg-green-100 text-green-700"
                : task.status === "ASSIGNED"
                  ? "bg-blue-100 text-blue-700"
                  : task.status === "COMPLETED"
                    ? "bg-gray-200 text-gray-700"
                    : "bg-yellow-100 text-yellow-700"
                }`}
            >
              {task.status}
            </span>
          </div>
          {role === "POSTER" && (
            <Link
              to={`/tasks/${task.id}/applications`}
              className="mt-4 block text-center bg-purple-600 text-white py-2 rounded"
            >
              View Applications
            </Link>
          )}
        </div>
      ))}
    </div>
  );
};

export default TaskList;
