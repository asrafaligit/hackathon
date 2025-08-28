// App.js
import React from "react";
import InvoiceDashboard from "./Components/Dashboard";

function App() {
  return (
    <div className="App">
      <header>
        <h1>Invoice Dashboard</h1>
      </header>
      <main>
        <InvoiceDashboard />
      </main>
      <footer>
        <small>© 2025 Your Company Name</small>
      </footer>
      <style jsx>{`
        /* Base reset */
        * {
          box-sizing: border-box;
          margin: 0;
          padding: 0;
        }
        html,
        body,
        #root,
        .App {
          height: 100%;
          background: white;
          color: #111;
          font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: flex-start;
          padding: 1rem 2rem;
        }
        header {
          margin-bottom: 2rem;
          text-align: center;
          text-transform: uppercase;
          font-weight: 900;
          font-size: 2.5rem;
          letter-spacing: 0.15em;
          color: #000;
          user-select: none;
          text-shadow: 1px 1px 2px rgba(0, 0, 0, 0.1),
            3px 3px 7px rgba(0, 0, 0, 0.07);
        }
        main {
          width: 100%;
          max-width: 1200px;
          box-shadow: 0 0 30px rgba(0, 0, 0, 0.07),
            0 10px 30px rgba(0, 0, 0, 0.1);
          border-radius: 15px;
          padding: 2rem;
          background: #fff;
          transition: box-shadow 0.3s ease;
        }
        main:hover {
          box-shadow: 0 0 40px rgba(0, 0, 0, 0.125),
            0 15px 40px rgba(0, 0, 0, 0.15);
          transform: translateY(-3px);
        }
        footer {
          margin-top: auto;
          font-size: 0.875rem;
          color: #555;
          user-select: none;
        }
        /* Scrollbar styling for better aesthetics */
        ::-webkit-scrollbar {
          width: 8px;
        }
        ::-webkit-scrollbar-track {
          background: #f1f1f1;
          border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb {
          background: #888;
          border-radius: 4px;
        }
        ::-webkit-scrollbar-thumb:hover {
          background: #555;
        }
      `}</style>
    </div>
  );
}

export default App;
