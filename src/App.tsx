import { useEffect, useState } from 'react';
import { Analytics } from '@vercel/analytics/react';
import './App.css';

function App() {
  const [health, setHealth] = useState<string>('Loading...');

  useEffect(() => {
    // Fetch health status from backend
    fetch('/api/health')
      .then((res) => res.json())
      .then((data) => setHealth(data.status))
      .catch((err) => {
        console.error('Failed to fetch health:', err);
        setHealth('Error');
      });
  }, []);

  return (
    <>
      <div className="container">
        <h1>Welcome to Kay</h1>
        <p>FastAPI with Vercel Web Analytics</p>
        
        <section className="info">
          <h2>Service Status</h2>
          <p>Health Status: <strong>{health}</strong></p>
        </section>

        <section className="features">
          <h2>Features</h2>
          <ul>
            <li>⚡ FastAPI backend</li>
            <li>⚛️ React frontend</li>
            <li>📊 Vercel Web Analytics enabled</li>
            <li>🚀 Ready for Vercel deployment</li>
          </ul>
        </section>

        <section className="analytics-info">
          <h2>Vercel Web Analytics</h2>
          <p>
            This application has Vercel Web Analytics integrated. Analytics events
            are automatically tracked when you interact with the page.
          </p>
          <p>
            To view your analytics data:
          </p>
          <ol>
            <li>Deploy your app to Vercel</li>
            <li>Go to your Vercel dashboard</li>
            <li>Select your project</li>
            <li>Click the <strong>Analytics</strong> tab</li>
          </ol>
          <p className="note">
            💡 <strong>Note:</strong> Check your browser's Network tab for requests to
            <code>/_vercel/insights/view</code> to verify analytics is working.
          </p>
        </section>
      </div>
      <Analytics />
    </>
  );
}

export default App;
