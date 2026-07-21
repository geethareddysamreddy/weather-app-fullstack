# 🌦️ AI Travel Weather Assistant

A full-stack weather application built with **React.js**, **FastAPI**, and **SQLite** that provides real-time weather information, a 5-day forecast, location-based insights, search history management, and data export functionality.

The application allows users to search weather information using multiple location formats, stores search history in a database, performs CRUD operations, and integrates external APIs to provide a richer travel experience.

---

## 🚀 Features

### 🌍 Weather Search
- Search weather by:
  - City
  - Zip/Postal Code
  - GPS Coordinates
  - Landmark
- Detect and use the user's current location
- Real-time weather data
- Weather icons
- Temperature, humidity, wind speed, pressure, visibility, sunrise, and sunset
- 5-day weather forecast

---

### 💡 Travel Recommendations

Provides useful travel suggestions based on weather conditions.

Examples:
- 🌧 Carry an umbrella if rain is expected.
- ☀ Wear sunscreen during high UV conditions.
- 💨 Avoid outdoor activities during strong winds.
- 🌫 Drive carefully during low visibility.
- 🌡 Stay hydrated during hot weather.

---

### 🗺 Additional Integrations

- Google Maps for searched locations
- YouTube travel videos related to the searched location

---

### 🗄 Database Features

Stores every weather search in a SQLite database.

Supports complete CRUD functionality:

- ✅ Create
- ✅ Read
- ✅ Update
- ✅ Delete

---

### 📤 Export Data

Export saved weather history as:

- CSV
- JSON
- PDF (Optional)

---

### 📱 Responsive Design

The application is fully responsive and works across:

- Desktop
- Tablet
- Mobile

---

## 🛠 Tech Stack

### Frontend

- React.js (Vite)
- React Router
- Axios
- React Icons
- CSS

### Backend

- FastAPI
- SQLAlchemy
- Pydantic
- SQLite
- Pandas

### APIs

- OpenWeather API
- Google Maps Embed API
- YouTube Data API

---

## 📂 Project Structure

```
weather-ai-assistant/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── services/
│   │   ├── App.jsx
│   │   └── main.jsx
│   ├── package.json
│   └── vite.config.js
│
├── backend/
│   ├── routers/
│   ├── services/
│   ├── models.py
│   ├── schemas.py
│   ├── database.py
│   ├── crud.py
│   ├── app.py
│   ├── requirements.txt
│   └── weather.db
│
├── screenshots/
├── README.md
└── .gitignore
```

---

# ⚙ Installation

## 1. Clone the repository

```bash
git clone https://github.com/<your-username>/weather-ai-assistant.git

cd weather-ai-assistant
```

---

## 2. Backend Setup

Navigate to backend

```bash
cd backend
```

Create virtual environment

```bash
python -m venv venv
```

Activate environment

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Start FastAPI server

```bash
uvicorn app:app --reload
```

Backend URL

```
http://localhost:8000
```

---

## 3. Frontend Setup

Open another terminal

```bash
cd frontend
```

Install dependencies

```bash
npm install
```

Run application

```bash
npm run dev
```

Frontend URL

```
http://localhost:5173
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend folder.

```env
OPENWEATHER_API_KEY=YOUR_OPENWEATHER_API_KEY
GOOGLE_MAPS_API_KEY=YOUR_GOOGLE_MAPS_API_KEY
YOUTUBE_API_KEY=YOUR_YOUTUBE_API_KEY
```

---

# 📌 API Endpoints

## Weather

```
GET /weather?location={location}
```

Returns the current weather for a location.

---

## Forecast

```
GET /forecast?location={location}
```

Returns a 5-day weather forecast.

---

## Search History

```
GET /history
```

Returns all saved weather searches.

---

## Create Search

```
POST /history
```

Stores weather search details.

---

## Update Record

```
PUT /history/{id}
```

Updates notes or favorite status.

---

## Delete Record

```
DELETE /history/{id}
```

Deletes a weather record.

---

## Export CSV

```
GET /export/csv
```

---

## Export JSON

```
GET /export/json
```

---

## Export PDF (Optional)

```
GET /export/pdf
```

---

# 🗄 Database Schema

| Field | Type |
|---------|------|
| id | Integer |
| location | String |
| latitude | Float |
| longitude | Float |
| temperature | Float |
| humidity | Integer |
| pressure | Integer |
| wind_speed | Float |
| visibility | Integer |
| weather_condition | String |
| notes | String |
| favorite | Boolean |
| created_at | DateTime |

---

# ⚠ Error Handling

The application gracefully handles:

- Invalid location names
- Empty input
- Invalid date ranges
- API failures
- Network errors
- Database errors

---

# 📸 Screenshots

Add screenshots of the application here.

Example:

```
screenshots/

home.png

weather.png

forecast.png

history.png

export.png
```

---

# 📹 Demo Video

Include a link to your project demonstration video.

Example:

```
https://drive.google.com/...
```

---

# ✅ Assessment Requirements Covered

| Requirement | Status |
|-------------|--------|
| Current Weather | ✅ |
| Current Location | ✅ |
| 5-Day Forecast | ✅ |
| Responsive UI | ✅ |
| Error Handling | ✅ |
| CRUD Operations | ✅ |
| SQLite Database | ✅ |
| REST APIs | ✅ |
| Google Maps Integration | ✅ |
| YouTube API Integration | ✅ |
| Data Export | ✅ |

---

# 🚀 Future Enhancements

- User Authentication
- Favorite Locations
- Weather Alerts
- Air Quality Index
- UV Index
- Hourly Forecast
- AI Chat Assistant
- Docker Deployment
- Redis Caching
- GitHub Actions CI/CD
- Cloud Deployment (AWS/Azure)

---

# 👩‍💻 Author

**Geetha Reddy**

AI Engineer | Data Engineer | Full Stack Developer

- GitHub: https://github.com/geethareddysamreddy
- LinkedIn: (https://www.linkedin.com/in/geetha-reddy-samreddy-1633b4228/)

---

## ⭐ Acknowledgements

- OpenWeather API
- Google Maps Platform
- YouTube Data API
- FastAPI
- React
- SQLAlchemy
