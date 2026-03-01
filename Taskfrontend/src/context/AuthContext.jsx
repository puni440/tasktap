import { createContext, useContext, useState, useEffect } from "react";
import api from "../api/axios";

// Create Context
const AuthContext = createContext();

// Provider Component
export const AuthProvider = ({ children }) => {
  const [user, setUser] = useState(null);
  const [role, setRole] = useState(null);
  const [loading, setLoading] = useState(true);

  // 🔄 Restore session on page refresh
  useEffect(() => {
    const token = localStorage.getItem("access_token");
    const storedRole = localStorage.getItem("role");

    if (token && storedRole) {
      // Restore Authorization header
      api.defaults.headers.common["Authorization"] = `Bearer ${token}`;

      setRole(storedRole);
      setUser({ role: storedRole });
    }

    setLoading(false);
  }, []);

  // 🔐 LOGIN FUNCTION
  const login = async (credentials) => {
    const response = await api.post("/accounts/login/", credentials);

    const { access, refresh } = response.data;

    // Extract role safely (based on your backend structure)
    const role = response.data?.user?.roles?.[response.data?.user?.roles?.length - 1] || null;

    // Store tokens
    localStorage.setItem("access_token", access);
    localStorage.setItem("refresh_token", refresh);
    localStorage.setItem("role", role);

    // Attach token to axios globally
    api.defaults.headers.common["Authorization"] = `Bearer ${access}`;

    setRole(role);
    setUser({ role });

    return response.data;
  };

  // 🚪 LOGOUT FUNCTION
  const logout = () => {
    localStorage.removeItem("access_token");
    localStorage.removeItem("refresh_token");
    localStorage.removeItem("role");

    delete api.defaults.headers.common["Authorization"];

    setUser(null);
    setRole(null);
  };

  return (
    <AuthContext.Provider
      value={{
        user,
        role,
        login,
        logout,
        loading,
      }}
    >
      {children}
    </AuthContext.Provider>
  );
};

// Custom Hook
export const useAuth = () => {
  return useContext(AuthContext);
};
