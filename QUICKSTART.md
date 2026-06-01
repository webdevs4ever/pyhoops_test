# PyHoops - Quick Start Guide

## 🚀 Getting Started Tomorrow

### Step 1: Backend Setup (5 minutes)

```bash
# Navigate to backend
cd pyhoops/backend

# Create virtual environment
python -m venv venv

# Activate it
# Mac/Linux:
source venv/bin/activate
# Windows:
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the Flask server
python app.py
```

✅ Backend should be running on `http://localhost:5000`

---

### Step 2: Frontend Setup (5 minutes)

Open a NEW terminal window:

```bash
# Navigate to frontend
cd pyhoops/frontend

# Install dependencies
npm install

# Start the dev server
npm run dev
```

✅ Frontend should be running on `http://localhost:5173`

---

### Step 3: Open the App

Open your browser and go to: `http://localhost:5173`

You should see:
- 5 player cards on the landing page
- Hover to flip them
- Click "More" to see player details
- Click "Enter Quiz Mode" to practice Python

---

## 🎯 What You Have

### ✅ Completed
- Wireframe mockup (pyhoops-wireframe.html)
- Complete project structure
- Flask backend with 5 hardcoded players
- React frontend with 3 screens
- Quiz mode with fill-in-the-blank challenges
- Beautiful basketball-themed UI

### 📝 Ready to Learn
- Refactor functions in `backend/services/stats_calculator.py`
- Complete quiz challenges
- Add error handling
- Optimize code

---

## 🏀 File Structure

```
pyhoops/
├── backend/
│   ├── app.py              ← Start here: Flask entry point
│   ├── routes/
│   │   ├── players.py      ← Hardcoded player data
│   │   └── stats.py        ← Fantasy points calculation
│   ├── services/
│   │   ├── stats_calculator.py  ← REFACTOR THIS for learning!
│   │   └── nba_api.py      ← Placeholder for v1.5
│   └── requirements.txt
│
└── frontend/
    ├── src/
    │   ├── App.jsx          ← Main React app
    │   ├── pages/
    │   │   ├── Landing.jsx      ← Screen 1: 5 player cards
    │   │   ├── PlayerDetail.jsx ← Screen 2: Full stats
    │   │   └── QuizMode.jsx     ← Screen 3: Python challenges
    │   └── components/
    │       └── PlayerCard.jsx   ← Flip card component
    └── package.json
```

---

## 🐛 Troubleshooting

### Backend won't start?
- Make sure Python 3.9+ is installed: `python --version`
- Make sure virtual environment is activated (you should see `(venv)` in terminal)
- Try: `pip install --upgrade pip` then reinstall requirements

### Frontend won't start?
- Make sure Node.js is installed: `node --version`
- Delete `node_modules` and run `npm install` again
- Try: `npm cache clean --force`

### CORS errors?
- Make sure backend is running first on port 5000
- Check Flask-CORS is installed: `pip show Flask-CORS`

---

## 🎓 Learning Exercises

Once everything is running:

1. **Quiz Mode**: Complete the fill-in-the-blank challenges
2. **Refactor**: Open `backend/services/stats_calculator.py` and improve the functions
3. **Add Features**: 
   - Add a "turnovers" field to stats
   - Calculate fantasy points including turnovers (-1 point each)
   - Display the prediction on the player detail page

---

## 📚 Next Steps (Future Sessions)

- v1.5: Connect to real NBA API (balldontlie.io)
- v2.0: Add PyTorch prediction model
- v2.5: User accounts and saved predictions

---

**You've got this! 🏀**

See you tomorrow. The hardest part is done - now it's just learning and having fun!
