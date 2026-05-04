import React, { useState } from 'react';
import axios from 'axios';
import './App.css';

const API_URL = 'http://localhost:8000/api/recommend/';

const SAMPLE_QUERIES = [
  'steel reinforcement bars for construction',
  'ordinary portland cement 53 grade',
  'coarse aggregates for concrete',
  'TMT bars for building',
  'ready mix concrete M30 grade'
];

function App() {
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState(null);

  const handleSubmit = async (e) => {
    e.preventDefault();
    
    if (!query.trim()) {
      setError('Please enter a product description');
      return;
    }

    setLoading(true);
    setError(null);
    setResult(null);

    try {
      const response = await axios.post(API_URL, { query: query.trim() });
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.error || 'Failed to fetch recommendations');
    } finally {
      setLoading(false);
    }
  };

  const handleSampleClick = (sample) => {
    setQuery(sample);
  };

  const getCategoryColor = (category) => {
    const colors = {
      cement: '#FF6B6B',
      steel: '#4ECDC4',
      concrete: '#45B7D1',
      aggregate: '#FFA07A',
      unknown: '#95A5A6'
    };
    return colors[category] || colors.unknown;
  };

  const getConfidenceColor = (confidence) => {
    if (confidence >= 0.8) return '#2ecc71';
    if (confidence >= 0.6) return '#f39c12';
    return '#e74c3c';
  };

  return (
    <div className="App">
      <div className="container">
        <header className="header">
          <h1>🏗️ BIS Standards Recommender</h1>
          <p>AI-powered recommendations for building materials</p>
        </header>

        <div className="search-section">
          <form onSubmit={handleSubmit}>
            <div className="input-group">
              <input
                type="text"
                value={query}
                onChange={(e) => setQuery(e.target.value)}
                placeholder="Enter product description (e.g., steel bars for construction)"
                className="search-input"
                disabled={loading}
              />
              <button 
                type="submit" 
                className="search-button"
                disabled={loading}
              >
                {loading ? 'Searching...' : 'Get Standards'}
              </button>
            </div>
          </form>

          <div className="sample-queries">
            <p>Try these:</p>
            <div className="sample-buttons">
              {SAMPLE_QUERIES.map((sample, idx) => (
                <button
                  key={idx}
                  onClick={() => handleSampleClick(sample)}
                  className="sample-button"
                  disabled={loading}
                >
                  {sample}
                </button>
              ))}
            </div>
          </div>
        </div>

        {loading && (
          <div className="loading">
            <div className="spinner"></div>
            <p>Analyzing and retrieving standards...</p>
          </div>
        )}

        {error && (
          <div className="error-box">
            <h3>❌ Error</h3>
            <p>{error}</p>
          </div>
        )}

        {result && result.error && (
          <div className="error-box">
            <h3>⚠️ No Results</h3>
            <p>{result.error}</p>
          </div>
        )}

        {result && !result.error && result.standards && (
          <div className="results">
            <div className="result-header">
              <h2>Recommended Standards</h2>
              <div className="result-meta">
                <span className="product-name">{result.product}</span>
                <span 
                  className="category-badge"
                  style={{ backgroundColor: getCategoryColor(result.category) }}
                >
                  {result.category}
                </span>
                {result.latency && (
                  <span className="latency">⚡ {result.latency}s</span>
                )}
              </div>
            </div>

            <div className="standards-grid">
              {result.standards.map((standard, idx) => (
                <div key={idx} className="standard-card">
                  <div className="card-header">
                    <h3 className="standard-code">{standard.code}</h3>
                    <span 
                      className="confidence-badge"
                      style={{ backgroundColor: getConfidenceColor(standard.confidence) }}
                    >
                      {Math.round(standard.confidence * 100)}%
                    </span>
                  </div>
                  <h4 className="standard-title">{standard.title}</h4>
                  <p className="standard-reason">{standard.reason}</p>
                </div>
              ))}
            </div>
          </div>
        )}

        {!loading && !result && !error && (
          <div className="welcome-message">
            <h2>Welcome! 👋</h2>
            <p>Enter a building material description to get BIS standard recommendations</p>
            <div className="features">
              <div className="feature">
                <span className="feature-icon">🎯</span>
                <span>Accurate Recommendations</span>
              </div>
              <div className="feature">
                <span className="feature-icon">⚡</span>
                <span>Fast Results</span>
              </div>
              <div className="feature">
                <span className="feature-icon">🔍</span>
                <span>RAG-Powered</span>
              </div>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}

export default App;
