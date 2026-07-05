import { useState } from 'react'
import './App.css'

function App() {
  const [city, setCity] = useState('')
  const [weather, setWeather] = useState(null)
  const [forecast, setForecast] = useState(null)
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)

  const API_BASE = 'http://127.0.0.1:8000'

  const fetchWeather = async (cityName) => {
    if (!cityName.trim()) return
    setLoading(true)
    setError('')
    setWeather(null)
    setForecast(null)

    try {
      const response = await fetch(`${API_BASE}/weather/${encodeURIComponent(cityName)}`)
      const data = await response.json()

      if (data.error || data.cod === '404' || data.cod === 404) {
        setError(data.error || `Couldn't find "${cityName}". Check the spelling and try again.`)
        setLoading(false)
        return
      }

      setWeather(data)

      const forecastRes = await fetch(`${API_BASE}/forecast/${encodeURIComponent(cityName)}`)
      const forecastData = await forecastRes.json()
      if (!forecastData.error) {
        const daily = {}
        forecastData.list.forEach(entry => {
          const day = entry.dt_txt.split(' ')[0]
          const hour = entry.dt_txt.split(' ')[1]
          if (!daily[day] || hour === '12:00:00') {
            daily[day] = entry
          }
        })
        setForecast(Object.values(daily).slice(0, 5))
      }
    } catch (err) {
      setError("Can't reach the weather server. Make sure the backend is running.")
    } finally {
      setLoading(false)
    }
  }

  const handleSearch = (e) => {
    e.preventDefault()
    fetchWeather(city)
  }

  const handleUseMyLocation = () => {
    if (!navigator.geolocation) {
      setError('Geolocation is not supported by your browser.')
      return
    }
    setLoading(true)
    navigator.geolocation.getCurrentPosition(
      (position) => fetchWeatherByCoords(position.coords.latitude, position.coords.longitude),
      () => {
        setError('Location access denied. Try searching by name instead.')
        setLoading(false)
      }
    )
  }

  const fetchWeatherByCoords = async (lat, lon) => {
    setError('')
    setWeather(null)
    setForecast(null)
    try {
      const response = await fetch(`${API_BASE}/weather-by-coords?lat=${lat}&lon=${lon}`)
      const data = await response.json()
      if (data.error) {
        setError(data.error)
      } else {
        setWeather(data)
        setCity(data.name)
        const forecastRes = await fetch(`${API_BASE}/forecast/${encodeURIComponent(data.name)}`)
        const forecastData = await forecastRes.json()
        if (!forecastData.error) {
          const daily = {}
          forecastData.list.forEach(entry => {
            const day = entry.dt_txt.split(' ')[0]
            const hour = entry.dt_txt.split(' ')[1]
            if (!daily[day] || hour === '12:00:00') daily[day] = entry
          })
          setForecast(Object.values(daily).slice(0, 5))
        }
      }
    } catch (err) {
      setError('Could not fetch weather for your location.')
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="page">
      <div className="app">
        <header className="hero">
          <h1>Weather</h1>
          <p className="tagline">Real-time conditions and 5-day outlook, anywhere in the world</p>
        </header>

        <form onSubmit={handleSearch} className="search-bar">
          <div className="search-input-wrap">
            <svg className="search-icon" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2">
              <circle cx="11" cy="11" r="8" />
              <line x1="21" y1="21" x2="16.65" y2="16.65" />
            </svg>
            <input
              type="text"
              placeholder="Search city, zip code, or landmark"
              value={city}
              onChange={(e) => setCity(e.target.value)}
            />
          </div>
          <button type="submit" className="btn-primary">Search</button>
          <button type="button" onClick={handleUseMyLocation} className="btn-ghost" title="Use my current location">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" width="18" height="18">
              <path d="M12 2a10 10 0 100 20 10 10 0 000-20z" />
              <path d="M12 8a4 4 0 100 8 4 4 0 000-8z" />
              <path d="M12 2v3M12 19v3M2 12h3M19 12h3" />
            </svg>
          </button>
        </form>

        {loading && (
          <div className="status-msg">
            <span className="spinner"></span> Loading...
          </div>
        )}
        {error && <div className="error-msg">{error}</div>}

        {weather && !error && (
          <>
            <div className="weather-card">
              <div className="weather-main">
                <div>
                  <p className="location">{weather.name}, {weather.sys?.country}</p>
                  <p className="temp">{Math.round(weather.main.temp)}°<span className="unit">C</span></p>
                  <p className="desc">{weather.weather[0].description}</p>
                </div>
                <img
                  className="weather-icon"
                  src={`https://openweathermap.org/img/wn/${weather.weather[0].icon}@2x.png`}
                  alt={weather.weather[0].description}
                />
              </div>
              <div className="weather-stats">
                <div className="stat">
                  <span className="stat-label">Feels like</span>
                  <span className="stat-value">{Math.round(weather.main.feels_like)}°C</span>
                </div>
                <div className="stat">
                  <span className="stat-label">Humidity</span>
                  <span className="stat-value">{weather.main.humidity}%</span>
                </div>
                <div className="stat">
                  <span className="stat-label">Wind</span>
                  <span className="stat-value">{weather.wind.speed} m/s</span>
                </div>
              </div>
            </div>

            {forecast && (
              <div className="forecast-section">
                <h3>5-day forecast</h3>
                <div className="forecast-grid">
                  {forecast.map((day) => (
                    <div key={day.dt} className="forecast-day">
                      <p className="forecast-date">
                        {new Date(day.dt_txt).toLocaleDateString('en-US', { weekday: 'short' })}
                      </p>
                      <img
                        src={`https://openweathermap.org/img/wn/${day.weather[0].icon}@2x.png`}
                        alt={day.weather[0].description}
                      />
                      <p className="forecast-temp">{Math.round(day.main.temp)}°</p>
                      <p className="forecast-desc">{day.weather[0].description}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </>
        )}

        {!weather && !error && !loading && (
          <div className="empty-state">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5" width="48" height="48">
              <path d="M17.5 19H9a7 7 0 116.71-9h.79a4.5 4.5 0 010 9z" />
            </svg>
            <p>Search for a city or use your location to see the weather</p>
          </div>
        )}
      </div>

      <footer className="footer">
        Built by Geetha Samreddy for the PM Accelerator AI Engineer Internship assessment.
        The Product Manager Accelerator Program supports PM professionals at every career stage —
        learn more on their <a href="https://www.linkedin.com/company/product-manager-accelerator" target="_blank" rel="noreferrer">LinkedIn page</a>.
      </footer>
    </div>
  )
}

export default App