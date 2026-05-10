import React, { useState, useEffect } from 'react';
import axios from 'axios';

interface Property {
  address: string;
  listing_price: number;
  days_on_market: number;
  investment_score: number;
  strategy: string;
  reasons: string[];
}

interface Report {
  report_date: string;
  total_properties: number;
  opportunities_count: number;
  average_listing_price: number;
  opportunities: Property[];
  summary: string;
}

const Dashboard: React.FC = () => {
  const [report, setReport] = useState<Report | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [error, setError] = useState<string | null>(null);
  const [username, setUsername] = useState<string>('');
  const [password, setPassword] = useState<string>('');

  const fetchReport = async () => {
    if (!username || !password) {
      setError('Please enter both username and password.');
      return;
    }

    setLoading(true);
    setError(null);
    try {
      // Sending credentials as query parameters to the backend
      const response = await axios.get('http://127.0.0.1:8000/report/daily', {
        params: { username, password }
      });
      setReport(response.data);
      setLoading(false);
    } catch (err) {
      setError('Failed to fetch daily report. Make sure the backend is running and credentials are correct.');
      setLoading(false);
    }
  };

  return (
    <div className="dashboard">
      <div className="credentials-form" style={{ marginBottom: '30px', padding: '20px', border: '1px solid #eee', borderRadius: '8px' }}>
        <h3>Enter NTREIS / MLS Credentials</h3>
        <div style={{ display: 'flex', gap: '10px', alignItems: 'center' }}>
          <input 
            type="text" 
            placeholder="Username" 
            value={username} 
            onChange={(e) => setUsername(e.target.value)}
            style={{ padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }}
          />
          <input 
            type="password" 
            placeholder="Password" 
            value={password} 
            onChange={(e) => setPassword(e.target.value)}
            style={{ padding: '8px', borderRadius: '4px', border: '1px solid #ccc' }}
          />
          <button 
            onClick={fetchReport} 
            disabled={loading}
            style={{ 
              padding: '10px 20px', 
              backgroundColor: '#2b6cb0', 
              color: 'white', 
              border: 'none', 
              borderRadius: '4px',
              cursor: 'pointer'
            }}
          >
            {loading ? 'Fetching...' : 'Fetch Daily Report'}
          </button>
        </div>
      </div>

      {loading && <div>Loading report... (This may take a few seconds)</div>}
      {error && <div style={{ color: 'red', marginBottom: '20px' }}>{error}</div>}
      
      {report && (
        <>
          <h2>Daily Investment Report - {report.report_date}</h2>
          
          <div className="summary-cards" style={{ display: 'flex', gap: '20px', marginBottom: '20px' }}>
        <div style={{ padding: '20px', border: '1px solid #ccc', borderRadius: '8px' }}>
          <h3>Total Analyzed</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>{report.total_properties}</p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #ccc', borderRadius: '8px', backgroundColor: '#e6fffa' }}>
          <h3>Opportunities</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold', color: '#2c7a7b' }}>{report.opportunities_count}</p>
        </div>
        <div style={{ padding: '20px', border: '1px solid #ccc', borderRadius: '8px' }}>
          <h3>Avg Listing Price</h3>
          <p style={{ fontSize: '24px', fontWeight: 'bold' }}>${report.average_listing_price.toLocaleString()}</p>
        </div>
      </div>

      <p><em>{report.summary}</em></p>

      <h3>Investment Opportunities</h3>
      <table style={{ width: '100%', borderCollapse: 'collapse' }}>
        <thead>
          <tr style={{ textAlign: 'left', borderBottom: '2px solid #eee' }}>
            <th>Address</th>
            <th>Price</th>
            <th>DOM</th>
            <th>Score</th>
            <th>Strategy</th>
          </tr>
        </thead>
        <tbody>
          {report.opportunities.map((prop, index) => (
            <tr key={index} style={{ borderBottom: '1px solid #eee' }}>
              <td style={{ padding: '10px 0' }}>{prop.address}</td>
              <td>${prop.listing_price.toLocaleString()}</td>
              <td>{prop.days_on_market}</td>
              <td>
                <span style={{ 
                  backgroundColor: prop.investment_score >= 8 ? '#c6f6d5' : '#feebc8',
                  padding: '2px 8px',
                  borderRadius: '12px',
                  fontSize: '0.9em'
                }}>
                  {prop.investment_score}/10
                </span>
              </td>
              <td>{prop.strategy}</td>
            </tr>
          ))}
        </tbody>
      </table>
        </>
      )}
    </div>
  );
};

export default Dashboard;
