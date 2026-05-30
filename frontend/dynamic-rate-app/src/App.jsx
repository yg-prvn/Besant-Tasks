import { useEffect, useState } from "react";
import "bootstrap/dist/css/bootstrap.min.css";

function App() {
  const [alerts, setAlerts] = useState([]);
  const [loading, setLoading] = useState(true);
  const [countdown, setCountdown] = useState(5);

  const fetchAlerts = async () => {
    try {
      const response = await fetch(
        "http://127.0.0.1:8000/api/get/alerts/"
      );

      const data = await response.json();

      setAlerts(data.data || []);
      setLoading(false);
    } catch (error) {
      console.error("Error fetching alerts:", error);
      setLoading(false);
    }
  };

  const dismissAlert = async (deviceId, alertId) => {
    try {
      const response = await fetch(
        `http://127.0.0.1:8000/api/delete/device/${deviceId}/`,
        {
          method: "DELETE",
        }
      );

      if (response.ok) {
        setAlerts((prevAlerts) =>
          prevAlerts.map((alert) =>
            alert.id === alertId
              ? { ...alert, dismissed: true }
              : alert
          )
        );
      } else {
        const errorData = await response.json();
        alert(errorData.message || "Failed to dismiss alert");
      }
    } catch (error) {
      console.error("Dismiss Error:", error);
      alert("Error dismissing alert");
    }
  };

  useEffect(() => {
    fetchAlerts();

    const fetchInterval = setInterval(() => {
      fetchAlerts();
      setCountdown(5);
    }, 5000);

    const countdownInterval = setInterval(() => {
      setCountdown((prev) => (prev > 1 ? prev - 1 : 5));
    }, 1000);

    return () => {
      clearInterval(fetchInterval);
      clearInterval(countdownInterval);
    };
  }, []);

  return (
    <div
      className="bg-dark text-light py-4"
      style={{ minHeight: "100vh" }}
    >
      <div className="container">
        <h1 className="text-center mb-4 fw-bold">
          Dynamic Rate-Limited IoT Telemetry Gateway
        </h1>

        <div className="card bg-secondary border-0 shadow-lg">
          <div className="card-header bg-black text-white">
            <h4 className="mb-0">
              🚨 Active Alerts Dashboard
            </h4>
          </div>

          <div className="card-body">
            {loading ? (
              <div className="text-center">
                <div
                  className="spinner-border text-light"
                  role="status"
                >
                  <span className="visually-hidden">
                    Loading...
                  </span>
                </div>

                <p className="mt-3">Loading alerts...</p>
              </div>
            ) : (
              <div className="table-responsive">
                <table className="table table-dark table-hover align-middle">
                  <thead>
                    <tr>
                      <th>ID</th>
                      <th>Device ID</th>
                      <th>Metric</th>
                      <th>Value</th>
                      <th>Threshold</th>
                      <th>Status</th>
                      <th>Created At</th>
                      <th>Action</th>
                    </tr>
                  </thead>

                  <tbody>
                    {alerts.length > 0 ? (
                      alerts.map((alert) => (
                        <tr key={alert.id}>
                          <td>{alert.id}</td>

                          <td>{alert.device_id}</td>

                          <td>{alert.metric}</td>

                          <td>
                            <span className="badge bg-danger fs-6">
                              {alert.value}
                            </span>
                          </td>

                          <td>{alert.threshold}</td>

                          <td>
                            {alert.dismissed ? (
                              <span className="badge bg-success">
                                Dismissed
                              </span>
                            ) : (
                              <span className="badge bg-warning text-dark">
                                Active
                              </span>
                            )}
                          </td>

                          <td>
                            {new Date(
                              alert.created_at
                            ).toLocaleString()}
                          </td>

                          <td>
                            <button
                              className={
                                alert.dismissed
                                  ? "btn btn-success btn-sm"
                                  : "btn btn-danger btn-sm"
                              }
                              disabled={alert.dismissed}
                              onClick={() =>
                                dismissAlert(
                                  alert.device_id,
                                  alert.id
                                )
                              }
                            >
                              {alert.dismissed
                                ? "Dismissed"
                                : "Dismiss"}
                            </button>
                          </td>
                        </tr>
                      ))
                    ) : (
                      <tr>
                        <td
                          colSpan="8"
                          className="text-center"
                        >
                          No Alerts Found
                        </td>
                      </tr>
                    )}
                  </tbody>
                </table>
              </div>
            )}
          </div>

          <div className="card-footer text-center text-light">
            <span className="me-2">
              🔄 Auto Refresh In:
            </span>

            <span
              className="badge bg-success fs-6"
              style={{ minWidth: "40px" }}
            >
              {countdown}
            </span>

            <span className="ms-2">sec</span>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;