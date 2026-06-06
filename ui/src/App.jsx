import React, { useState } from 'react';

function App() {
  const [userId, setUserId] = useState('');
  const [items, setItems] = useState([]);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleFetchRecommendations = async () => {
    if (!userId.trim()) {
      setError("Please enter a valid Customer ID Token.");
      return;
    }
    setLoading(true);
    setError(null);
    setItems([]);

    try {
      const response = await fetch(`http://127.0.0.1:8000/recommendations?user_id=${encodeURIComponent(userId.trim())}`);
      if (!response.ok) throw new Error(`Server returned status code: ${response.status}`);
      const data = await response.json();
      if (data.status === "success" && Array.isArray(data.items)) {
        setItems(data.items);
      } else {
        throw new Error("Invalid response format received from API.");
      }
    } catch (err) {
      setError(err.message || "Failed to reach backend API.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ padding: '40px 20px', fontFamily: 'sans-serif', maxWidth: '700px', margin: '40px auto', backgroundColor: '#ffffff' }}>
      <h2 style={{ color: '#1a73e8' }}>E-Commerce Product Recommendation Engine</h2>
      <hr style={{ border: '0', borderTop: '1px solid #e0e0e0', marginBottom: '24px' }} />

      <div style={{ display: 'flex', gap: '12px', marginBottom: '24px' }}>
        <input 
          type="text" 
          placeholder="Enter Customer ID Token" 
          value={userId}
          onChange={(e) => setUserId(e.target.value)}
          style={{ padding: '12px', fontSize: '15px', flex: '1', borderRadius: '6px', border: '1px solid #dadce0' }}
        />
        <button 
          onClick={handleFetchRecommendations} 
          disabled={loading}
          style={{ padding: '12px 24px', backgroundColor: '#1a73e8', color: '#fff', border: 'none', borderRadius: '6px', cursor: 'pointer' }}
        >
          {loading ? 'Generating...' : 'Generate Items'}
        </button>
      </div>

      {error && <div style={{ color: '#c5221f', marginBottom: '24px' }}>⚠️ Error: {error}</div>}

      <div style={{ backgroundColor: '#f8f9fa', padding: '20px', borderRadius: '8px' }}>
        <h3>Recommended Product SKUs:</h3>
        {items.length > 0 ? (
          <ul>
            {items.map((item) => (
              /* Using the unique item SKU string as the key instead of the array index */
              <li key={item} style={{ fontFamily: 'monospace', padding: '4px 0' }}>
                {item}
              </li>
            ))}
          </ul>
        ) : (
          !loading && <p>No items requested yet.</p>
        )}
        {loading && <p style={{ color: '#1a73e8' }}>Querying deep recommendation vectors...</p>}
      </div>
    </div>
  );
}

export default App;
