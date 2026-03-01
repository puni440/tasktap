import { useEffect, useState } from "react";
import { useParams } from "react-router-dom";
import api from "../api/axios";

const TaskApplications = () => {
  const { taskId } = useParams();
  const [applications, setApplications] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchApplications = async () => {
      try {
        const response = await api.get(`/tasks/${taskId}/applications/`);
        setApplications(response.data);
      } catch (err) {
        alert("Failed to load applications.");
      } finally {
        setLoading(false);
      }
    };

    fetchApplications();
  }, [taskId]);

  if (loading) return <div>Loading applications...</div>;

  if (applications.length === 0)
    return <div>No applications yet.</div>;

  return (
    <div className="space-y-4">
      <h2 className="text-2xl font-bold mb-4">
        Task Applications
      </h2>

      {applications.map((app) => (
        <div
          key={app.id}
          className="bg-white p-6 rounded shadow"
        >
          <div className="font-semibold text-lg">
            {app.worker}
          </div>

          <div className="text-gray-600 mt-2">
            {app.cover_message}
          </div>

          <div className="mt-2">
            Expected: ₹ {app.expected_price}
          </div>

          <div className="mt-2 text-sm text-gray-500">
            Status: {app.status}
          </div>
        </div>
      ))}
    </div>
  );
};

export default TaskApplications;
