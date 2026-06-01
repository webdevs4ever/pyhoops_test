# PyHoops 🏀

**Fantasy Basketball Prediction App with Interactive Python Learning**

PyHoops is a web application that predicts fantasy basketball points based on recent NBA data, with an integrated quiz mode for learning Python through real codebase examples.

---

## 🎯 Project Goals

- Predict fantasy points for NBA players using recent performance data
- Learn Python, Flask, React, and PyTorch through hands-on development
- Build a production-ready full-stack application

---

## 🏗️ Tech Stack

### Backend
- **Python 3.9+**
- **Flask** - Web framework
- **PyTorch** - Machine learning (to be added later)
- **Requests** - API calls to NBA data sources

### Frontend
- **React** - UI framework
- **Tailwind CSS** - Styling (or custom CSS based on wireframe)
- **Axios** - HTTP client

---

## 📁 Project Structure

```
pyhoops/
├── backend/
│   ├── app.py                 # Flask application entry point
│   ├── routes/
│   │   ├── players.py         # Player-related endpoints
│   │   └── stats.py           # Stats calculation endpoints
│   ├── services/
│   │   ├── nba_api.py         # NBA data fetching
│   │   ├── predictor.py       # Fantasy points prediction
│   │   └── stats_calculator.py # Stats calculations
│   ├── models/
│   │   └── player.py          # Player data models
│   ├── requirements.txt       # Python dependencies
│   └── config.py              # Configuration
│
├── frontend/
│   ├── public/
│   │   └── index.html
│   ├── src/
│   │   ├── components/
│   │   │   ├── PlayerCard.jsx
│   │   │   ├── StatsTable.jsx
│   │   │   └── QuizChallenge.jsx
│   │   ├── pages/
│   │   │   ├── Landing.jsx
│   │   │   ├── PlayerDetail.jsx
│   │   │   └── QuizMode.jsx
│   │   ├── styles/
│   │   │   └── main.css
│   │   ├── App.jsx
│   │   └── index.jsx
│   ├── package.json
│   └── vite.config.js
│
└── README.md
```

---

## 🚀 Quick Start

### Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
# On Mac/Linux:
source venv/bin/activate
# On Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run Flask server
python app.py
```

Backend will run on `http://localhost:5000`

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

Frontend will run on `http://localhost:5173`

---

## 📊 v1.0 Features

### Screen 1: Landing Page
- Display 5 hardcoded NBA players
- Flip cards to reveal last 10 games stats
- "More" link navigates to player detail

**Note:** Code for randomly selecting top performers is commented out for future use.

### Screen 2: Player Detail
- Full stats table for last 10 games
- Season average displayed in card layout
- "Quiz Mode" button to enter learning sandbox

### Screen 3: Quiz Mode
- Fill-in-the-blank Python challenges
- Uses actual functions from the PyHoops codebase
- Learn Python concepts: loops, conditionals, API calls, data processing

---

## 🎓 Learning Path & Refactoring Exercises

This project is designed to teach Python through hands-on coding. After completing the quiz challenges, you can refactor and improve the actual codebase functions.

### Planned Refactoring Exercises (Added to README as requested):

1. **Player Page View Function Refactoring**
   - Location: `backend/routes/players.py`
   - Task: Refactor the `get_player_detail()` function
   - Goals:
     - Break down into smaller, reusable functions
     - Add error handling
     - Implement caching for API responses
     - Add type hints
     - Write unit tests

2. **Stats Calculator Optimization**
   - Location: `backend/services/stats_calculator.py`
   - Task: Optimize the averaging and aggregation functions
   - Goals:
     - Use pandas for efficient data manipulation
     - Implement vectorized operations
     - Add performance benchmarking

3. **API Client Improvements**
   - Location: `backend/services/nba_api.py`
   - Task: Enhance the NBA API client
   - Goals:
     - Implement retry logic
     - Add request rate limiting
     - Create mock responses for testing
     - Handle edge cases (player not found, API down)

4. **Fantasy Points Predictor (PyTorch)**
   - Location: `backend/services/predictor.py`
   - Task: Upgrade from simple averaging to ML model
   - Goals:
     - Build simple PyTorch neural network
     - Train on historical data
     - Implement model evaluation metrics
     - Save/load trained models

---

## 🏀 Fantasy Scoring System

**Standard League Scoring** (v1.0):
- Points: 1 point per point scored
- Rebounds: 1.2 points per rebound
- Assists: 1.5 points per assist
- Steals: 3 points per steal
- Blocks: 3 points per block
- Turnovers: -1 point per turnover

---

## 📡 API Integration

### NBA Stats API Options

1. **NBA Official API** (free, unofficial)
   - Endpoint: `https://stats.nba.com/`
   - No API key required
   - Rate limits apply

2. **balldontlie.io** (free tier available)
   - Endpoint: `https://www.balldontlie.io/api/v1/`
   - Simple RESTful API
   - Good for learning

3. **SportsData.io** (paid, but has free trial)
   - Most comprehensive
   - Real-time data

**v1.0 will use**: balldontlie.io or mock data for development

---

## 🎯 Roadmap

### Phase 1: Basic Flask + React App (v1.0) ✅
- [x] Wireframe design
- [ ] Flask backend with hardcoded players
- [ ] React frontend with 3 screens
- [ ] Basic stats display (last 10 games, season average)
- [ ] Quiz mode with fill-in-the-blank challenges

### Phase 2: Live Data Integration (v1.5)
- [ ] Connect to NBA stats API
- [ ] Real-time data fetching
- [ ] Database for caching player data
- [ ] Error handling and loading states

### Phase 3: PyTorch Predictions (v2.0)
- [ ] Build simple prediction model
- [ ] Train on historical data
- [ ] Display prediction confidence
- [ ] Compare simple average vs ML prediction

### Phase 4: Enhanced Features (v2.5+)
- [ ] User accounts and saved predictions
- [ ] Compare multiple players
- [ ] Weekly/daily prediction leaderboards
- [ ] Advanced quiz challenges
- [ ] Custom fantasy scoring systems

---

## 🧪 Testing

```bash
# Backend tests
cd backend
pytest

# Frontend tests
cd frontend
npm test
```

---

## 🤝 Contributing

This is a learning project! Feel free to:
- Refactor code and submit improvements
- Add new quiz challenges
- Enhance the UI/UX
- Implement advanced features

---

## 📝 Notes

- **Hardcoded Players (v1.0)**: LeBron James, Stephen Curry, Kevin Durant, Giannis Antetokounmpo, Luka Dončić
- **Code comments**: Functions for random top performer selection are commented out - will be activated in v1.5
- **Learning Focus**: This project prioritizes learning Python fundamentals before adding complexity

---

## 📚 Resources

### Python Learning
- [Official Python Docs](https://docs.python.org/3/)
- [Flask Documentation](https://flask.palletsprojects.com/)
- [Real Python Tutorials](https://realpython.com/)

### PyTorch
- [PyTorch Tutorials](https://pytorch.org/tutorials/)
- [Deep Learning with PyTorch](https://pytorch.org/deep-learning-with-pytorch)

### NBA Data
- [NBA Stats API Documentation](https://github.com/swar/nba_api)
- [balldontlie API Docs](https://www.balldontlie.io/home.html)

---

## 📄 License

MIT License - Feel free to use this project for learning and development.

---

**Built with 🏀 and Python**

Happy coding! Pick this up tomorrow and let's build something awesome.
