import React, { useEffect, useRef } from 'react';
import mapboxgl from 'mapbox-gl';
import 'mapbox-gl/dist/mapbox-gl.css';
import fireData from './enriched_fire_data.json';

mapboxgl.accessToken = import.meta.env.VITE_MAPBOX_TOKEN;

function App() {
  const mapContainer = useRef(null);
  const map = useRef(null);

  useEffect(() => {
    if (map.current) return;
    
    map.current = new mapboxgl.Map({
      container: mapContainer.current,
      style: 'mapbox://styles/mapbox/dark-v11',
      center: [-105.27, 40.01], // Boulder, CO
      zoom: 4
    });

    fireData.forEach((fire) => {
      // Create a custom HTML element for the marker
      const el = document.createElement('div');
      el.innerHTML = '🔥';
      el.style.fontSize = '24px';
      el.style.cursor = 'pointer';

      // Click Event to call the Flask AI
      el.addEventListener('click', async () => {
        try {
          const response = await fetch('http://127.0.0.1:5000/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              temp: fire.temp,          
              humidity: fire.humidity,
              wind_speed: fire.wind_speed
            })
          });
          
          const data = await response.json();

          // Create the popup immediately on click
          new mapboxgl.Popup({ offset: 25, closeButton: true })
            .setLngLat([parseFloat(fire.longitude), parseFloat(fire.latitude)])
            .setHTML(`
              <div style="color: #333; padding: 10px; font-family: sans-serif;">
                <h3 style="margin: 0 0 5px 0;">AI Fire Risk</h3>
                <p style="font-size: 1.2em; margin: 0;">Risk Score: <strong>${data.risk_score}%</strong></p>
                <hr />
                <p style="font-size: 0.8em; color: #666;">Location: ${fire.latitude}, ${fire.longitude}</p>
              </div>
            `)
            .addTo(map.current);
            
        } catch (error) {
            console.error("AI Server Error:", error);
            alert("Make sure your Flask server (app.py) is running!");
        }
      });

      // Add the marker to the map
      new mapboxgl.Marker(el)
        .setLngLat([parseFloat(fire.longitude), parseFloat(fire.latitude)])
        .addTo(map.current);
    });
  }, []);

  return <div ref={mapContainer} style={{ width: '100vw', height: '100vh' }} />;
}

export default App;