import React, { useEffect, useState } from "react";

const BACKEND_URL = "http://localhost:5000"; // Update if using a different backend URL

function InvoiceDashboard() {
  const [invoices, setInvoices] = useState([]);
  const [loading, setLoading] = useState(true);
  const [flagged, setFlagged] = useState({});
  const [error, setError] = useState(null);

  useEffect(() => {
    fetch(`${BACKEND_URL}/invoices`)
      .then((resp) => resp.json())
      .then((data) => {
        setInvoices(data);
        setLoading(false);
      })
      .catch((e) => {
        setError("Could not fetch invoices.");
        setLoading(false);
      });
  }, []);

  // Trigger download invoice for record
  const handleDownload = (record) => {
    fetch(`${BACKEND_URL}/download/${record.id}`, { method: "POST" }).then(() =>
      window.location.reload()
    );
  };

  // Trigger parse invoice for record
  const handleParse = (record) => {
    fetch(`${BACKEND_URL}/parse/${record.id}`, { method: "POST" }).then(() =>
      window.location.reload()
    );
  };

  // Handle "flag for review"
  const toggleFlag = (id) => {
    setFlagged((prev) => ({ ...prev, [id]: !prev[id] }));
  };

  if (loading) return <div>Loading...</div>;
  if (error) return <div style={{ color: "red" }}>{error}</div>;
  if (!invoices.length) return <div>No invoices found.</div>;

  return (
    <div style={{ padding: 16 }}>
      <h2>Invoice Dashboard</h2>
      <table style={{ borderCollapse: "collapse", width: "100%" }}>
        <thead>
          <tr>
            <th>Invoice No</th>
            <th>Date</th>
            <th>Airline</th>
            <th>Amount</th>
            <th>GSTIN</th>
            <th>Status</th>
            <th>Download</th>
            <th>Parse</th>
            <th>Open PDF</th>
            <th>Flag for Review</th>
            <th>Action/Error</th>
          </tr>
        </thead>
        <tbody>
          {invoices.map((inv) => (
            <tr key={inv.id || inv.invoice_no}>
              <td>{inv.invoice_no || "-"}</td>
              <td>{inv.date || "-"}</td>
              <td>{inv.airline || "-"}</td>
              <td>{inv.amount || "-"}</td>
              <td>{inv.gstin || "-"}</td>
              <td>
                {inv.download_status === "Success" ? (
                  <span
                    style={{
                      backgroundColor: "#c8e6c9",
                      padding: "2px 8px",
                      borderRadius: 4,
                    }}
                  >
                    Downloaded
                  </span>
                ) : inv.download_status === "Error" ? (
                  <span
                    style={{
                      backgroundColor: "#ffcdd2",
                      padding: "2px 8px",
                      borderRadius: 4,
                    }}
                  >
                    Download Error
                  </span>
                ) : (
                  <span
                    style={{
                      backgroundColor: "#fff9c4",
                      padding: "2px 8px",
                      borderRadius: 4,
                    }}
                  >
                    Pending
                  </span>
                )}
                {inv.parse_status === "Success" && (
                  <span
                    style={{
                      backgroundColor: "#b3e5fc",
                      marginLeft: 4,
                      padding: "2px 8px",
                      borderRadius: 4,
                    }}
                  >
                    Parsed
                  </span>
                )}
                {inv.parse_status === "Error" && (
                  <span
                    style={{
                      backgroundColor: "#ffccbc",
                      marginLeft: 4,
                      padding: "2px 8px",
                      borderRadius: 4,
                    }}
                  >
                    Parse Error
                  </span>
                )}
              </td>
              <td>
                <button
                  disabled={inv.download_status === "Success"}
                  onClick={() => handleDownload(inv)}
                >
                  Download
                </button>
              </td>
              <td>
                <button
                  disabled={
                    inv.download_status !== "Success" ||
                    inv.parse_status === "Success"
                  }
                  onClick={() => handleParse(inv)}
                >
                  Parse
                </button>
              </td>
              <td>
                {inv.pdf_url ? (
                  <a
                    href={inv.pdf_url}
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    Open PDF
                  </a>
                ) : (
                  <span style={{ color: "#b0b0b0" }}>--</span>
                )}
              </td>
              <td>
                <input
                  type="checkbox"
                  checked={!!flagged[inv.id || inv.invoice_no]}
                  onChange={() => toggleFlag(inv.id || inv.invoice_no)}
                />
              </td>
              <td>
                {inv.download_status === "Error" ||
                inv.parse_status === "Error" ? (
                  <span style={{ color: "red" }}>!</span>
                ) : (
                  "-"
                )}
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}

export default InvoiceDashboard;
