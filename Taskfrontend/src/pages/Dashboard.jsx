import { useEffect, useState } from "react";
import api from "../api/axios";
import { useAuth } from "../context/AuthContext";

const Dashboard = () => {
  const { role } = useAuth();
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchDashboardData = async () => {
      try {
        const response = await api.get("/tasks/dashboard-stats/");
        setStats(response.data);
      } catch (err) {
        console.error("Failed to load dashboard");
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  if (loading) return <div>Loading dashboard...</div>;

  if (!stats) return <div>No data available</div>;

  return (
    <div>
      <h2 className="text-2xl font-bold mb-6">
        Welcome {role}
      </h2>

      <div className="grid md:grid-cols-3 gap-6">

        {/* POSTER DASHBOARD */}
        {role === "POSTER" && (
          <>
            <DashboardCard
              title="Total Tasks"
              value={stats.total_tasks}
              color="bg-blue-500"
            />
            <DashboardCard
              title="Open Tasks"
              value={stats.open_tasks}
              color="bg-green-500"
            />
            <DashboardCard
              title="Assigned Tasks"
              value={stats.assigned_tasks}
              color="bg-yellow-500"
            />
          </>
        )}

        {/* WORKER DASHBOARD */}
        {role === "WORKER" && (
          <>
            <DashboardCard
              title="Total Applications"
              value={stats.total_applications}
              color="bg-purple-500"
            />
            <DashboardCard
              title="Accepted Tasks"
              value={stats.accepted_tasks}
              color="bg-green-500"
            />
            <DashboardCard
              title="Pending Applications"
              value={stats.pending_applications}
              color="bg-orange-500"
            />
          </>
        )}
      </div>
    </div>
  );
};

const DashboardCard = ({ title, value, color }) => {
  return (
    <div className={`p-6 rounded text-white ${color}`}>
      <h3 className="text-lg">{title}</h3>
      <p className="text-3xl font-bold mt-2">{value}</p>
    </div>
  );
};

export default Dashboard;
