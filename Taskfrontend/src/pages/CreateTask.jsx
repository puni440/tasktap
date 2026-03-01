import { useState } from "react";
import { useNavigate } from "react-router-dom";
import api from "../api/axios";

const CreateTask = () => {
  const navigate = useNavigate();

  const [form, setForm] = useState({
    title: "",
    description: "",
    budget_type: "FIXED",
    budget_amount: "",
    currency: "INR",
    location: "",
    is_remote: false,
    start_date: "",
    end_date: "",
    is_urgent: false,
  });

  const [errors, setErrors] = useState({});
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value, type, checked } = e.target;

    setForm({
      ...form,
      [name]: type === "checkbox" ? checked : value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setErrors({});
    setLoading(true);

    try {
      await api.post("/task/create/", form);

      alert("Task created successfully!");
      navigate("/tasks");

    } catch (err) {
      if (err.response && err.response.data) {
        setErrors(err.response.data);
      } else {
        setErrors({ general: ["Failed to create task"] });
      }
    } finally {
      setLoading(false);
    }
  };

return (
  <div >
    <div className="max-w-3xl mx-auto bg-white p-8 rounded-xl shadow-lg">

      <h2 className="text-3xl font-semibold mb-8 text-gray-800">
        Create Task
      </h2>

      <form
        onSubmit={handleSubmit}
        className="space-y-6"
      >

        {/* Title */}
        <div>
          <input
            type="text"
            name="title"
            placeholder="Task Title"
            value={form.title}
            onChange={handleChange}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            required
          />
          {errors.title && (
            <p className="text-red-500 text-sm mt-1">{errors.title[0]}</p>
          )}
        </div>

        {/* Description */}
        <div>
          <textarea
            name="description"
            placeholder="Task Description"
            value={form.description}
            onChange={handleChange}
            rows="4"
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            required
          />
          {errors.description && (
            <p className="text-red-500 text-sm mt-1">{errors.description[0]}</p>
          )}
        </div>

        {/* Budget Type */}
        <div>
          <select
            name="budget_type"
            value={form.budget_type}
            onChange={handleChange}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          >
            <option value="FIXED">Fixed</option>
            <option value="HOURLY">Hourly</option>
          </select>
        </div>

        {/* Budget + Currency */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <input
              type="number"
              name="budget_amount"
              placeholder="Budget Amount"
              value={form.budget_amount}
              onChange={handleChange}
              className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              required
            />
            {errors.budget_amount && (
              <p className="text-red-500 text-sm mt-1">
                {errors.budget_amount[0]}
              </p>
            )}
          </div>

          <input
            type="text"
            name="currency"
            value={form.currency}
            onChange={handleChange}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        {/* Location */}
        <div>
          <input
            type="text"
            name="location"
            placeholder="Location"
            value={form.location}
            onChange={handleChange}
            className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
          />
        </div>

        {/* Checkboxes */}
        <div className="flex flex-col md:flex-row gap-4">
          <label className="flex items-center gap-2 text-gray-700">
            <input
              type="checkbox"
              name="is_remote"
              checked={form.is_remote}
              onChange={handleChange}
              className="w-4 h-4"
            />
            Remote Work
          </label>

          <label className="flex items-center gap-2 text-gray-700">
            <input
              type="checkbox"
              name="is_urgent"
              checked={form.is_urgent}
              onChange={handleChange}
              className="w-4 h-4"
            />
            Mark as Urgent
          </label>
        </div>

        {/* Dates */}
        <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <label className="block text-sm text-gray-600 mb-1">
              Start Date
            </label>
            <input
              type="date"
              name="start_date"
              value={form.start_date}
              onChange={handleChange}
              className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          <div>
            <label className="block text-sm text-gray-600 mb-1">
              End Date
            </label>
            <input
              type="date"
              name="end_date"
              value={form.end_date}
              onChange={handleChange}
              className="w-full p-3 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>
        </div>

        {/* General Error */}
        {errors.general && (
          <p className="text-red-500 text-sm">{errors.general[0]}</p>
        )}

        {/* Submit Button */}
        <button
          type="submit"
          disabled={loading}
          className="w-full bg-blue-600 text-white py-3 rounded-lg font-medium hover:bg-blue-700 transition duration-200 disabled:opacity-50"
        >
          {loading ? "Creating..." : "Create Task"}
        </button>

      </form>
    </div>
  </div>
);
};

export default CreateTask;
