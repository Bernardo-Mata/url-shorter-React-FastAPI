import { useState } from 'react';
import './App.css'

function App() {
  const [longUrl, setLongUrl] = useState('');
  const [shortUrl, setShortUrl] = useState('');
  
  const handleShorten = async () => {
    try {
      const response = await fetch('http://localhost:8000/shorten', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ target_url: longUrl }),
      });
      const data = await response.json();
      setShortUrl(data.short_url);
    } catch (error) {
      console.error('Error acortando la URL:', error);
    }
  }
  return (
    <div className="container">
      <h1>Mi Acortador de URLs</h1>

      <input
        type="text"
        placeholder="Pega tu URL larga aquí..."
        value={longUrl}
        onChange={(e) => setLongUrl(e.target.value)}
      />
      <button onClick={handleShorten}>Acortar</button>

      {shortUrl && (
        <div>
          <h2>URL Acortada:</h2>
          <p>
            <a href={shortUrl} target="_blank" rel="noopener noreferrer">
              {shortUrl}
            </a>
          </p>
        </div>
      )}

    </div>


  )
}

export default App