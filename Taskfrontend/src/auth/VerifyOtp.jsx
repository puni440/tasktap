import { useState, useEffect } from "react";
import { useNavigate, useLocation } from "react-router-dom";
import api from "../api/axios";

const VerifyOtp = () => {
  const navigate = useNavigate();
  const location = useLocation();

  const destinationFromState = location.state?.destination || "";

  const [form, setForm] = useState({
    destination: destinationFromState,
    otp: "",
  });

  const [errors, setErrors] = useState({});
  const [loading, setLoading] = useState(false);
  const [resendLoading, setResendLoading] = useState(false);

  // 🔐 Redirect if no destination
  useEffect(() => {
    if (!destinationFromState) {
      navigate("/register");
    }
  }, [destinationFromState, navigate]);

  // 🔄 Handle input change
  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  // ✅ Verify OTP
  const handleSubmit = async (e) => {
    e.preventDefault();
    setErrors({});
    setLoading(true);

    try {
      var response = await api.post("/accounts/verify-email-otp/", {
        "email": form.destination,
        "otp": form.otp,
        "purpose": "REGISTRATION"
      });

      alert("OTP verified successfully!");
      navigate("/login");

    } catch (err) {
      if (err.response && err.response.data) {
        setErrors(err.response.data);
      } else {
        setErrors({ general: ["Something went wrong."] });
      }
    } finally {
      setLoading(false);
    }
  };

  // 🔁 Resend OTP
  const handleResend = async () => {
    setResendLoading(true);
    setErrors({});

    try {
      await api.post("/accounts/send-email-otp/", {
        email: form.destination,
        purpose: "REGISTRATION",
      });

      alert("OTP resent successfully!");

    } catch (err) {
      if (err.response && err.response.data) {
        setErrors(err.response.data);
      } else {
        setErrors({ general: ["Failed to resend OTP."] });
      }
    } finally {
      setResendLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <form
        onSubmit={handleSubmit}
        className="bg-white p-8 rounded-lg shadow-md w-96"
      >
        <h2 className="text-2xl font-bold mb-6 text-center">
          Verify OTP
        </h2>

        {/* Destination Field */}
        <label className="block text-sm font-medium mb-1">
          Email / Phone
        </label>
        <input
          type="text"
          name="destination"
          value={form.destination}
          className="w-full mb-3 p-2 border rounded bg-gray-100"
          readOnly
        />

        {/* OTP Field */}
        <label className="block text-sm font-medium mb-1">
          Enter OTP
        </label>
        <input
          type="text"
          name="otp"
          value={form.otp}
          onChange={handleChange}
          className="w-full mb-2 p-2 border rounded"
          placeholder="Enter 6-digit OTP"
          required
        />

        {errors.otp && (
          <p className="text-red-500 text-sm mb-2">
            {errors.otp[0]}
          </p>
        )}

        {errors.destination && (
          <p className="text-red-500 text-sm mb-2">
            {errors.destination[0]}
          </p>
        )}

        {errors.general && (
          <p className="text-red-500 text-sm mb-2">
            {errors.general[0]}
          </p>
        )}

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-green-600 text-white py-2 rounded hover:bg-green-700 transition"
        >
          {loading ? "Verifying..." : "Verify OTP"}
        </button>

        <p className="text-sm text-center mt-4">
          Didn't receive OTP?{" "}
          <button
            type="button"
            onClick={handleResend}
            disabled={resendLoading}
            className="text-blue-600 hover:underline"
          >
            {resendLoading ? "Sending..." : "Resend"}
          </button>
        </p>
      </form>
    </div>
  );
};

export default VerifyOtp;
