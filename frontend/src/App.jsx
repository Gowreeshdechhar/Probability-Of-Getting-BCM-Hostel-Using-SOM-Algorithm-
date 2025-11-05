import React, { useState } from "react";
import axios from "axios";

const App = () => {
  const [formData, setFormData] = useState({
    student_id: "",
    caste: "",
    income: "",
    distance_km: "",
    academic_score: "",
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    setFormData({ ...formData, [e.target.name]: e.target.value });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResult(null);

    try {
      const response = await axios.post("http://127.0.0.1:8000/predict/", formData);
      setResult(response.data.predicted_cluster);
    } catch (error) {
      console.error("Prediction failed:", error);
      setResult("Error connecting to backend");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gray-100">
      <div className="bg-white p-8 rounded-2xl shadow-lg w-full max-w-md">
        <h1 className="text-2xl font-bold text-center text-gray-700 mb-6">
          🏫 Hostel Admission Predictor
        </h1>

        <form onSubmit={handleSubmit} className="space-y-4">
          {[
            { name: "student_id", label: "Student ID", type: "text" },
            { name: "caste", label: "Caste (e.g., OBC, SC, ST, GENERAL)", type: "text" },
            { name: "income", label: "Family Income", type: "number" },
            { name: "distance_km", label: "Distance (km)", type: "number" },
            { name: "academic_score", label: "Academic Score (CGPA)", type: "number" },
          ].map((field) => (
            <div key={field.name}>
              <label className="block font-medium text-gray-600 mb-1">
                {field.label}
              </label>
              <input
                type={field.type}
                name={field.name}
                value={formData[field.name]}
                onChange={handleChange}
                required
                className="w-full p-2 border border-gray-300 rounded-md focus:ring focus:ring-blue-200"
              />
            </div>
          ))}

          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 hover:bg-blue-700 text-white font-semibold py-2 rounded-md"
          >
            {loading ? "Predicting..." : "Predict Hostel Eligibility"}
          </button>
        </form>

        {result && (
          <div className="mt-6 p-3 rounded-lg text-center text-lg font-semibold bg-green-100 text-green-700">
            🎯 Predicted Cluster: {result}
          </div>
        )}
      </div>
    </div>
  );
};

export default App;
