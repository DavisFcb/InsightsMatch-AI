# Real-Time Financial Dashboard - Quick Start

## 🚀 Quick Start Guide

### Backend Setup (Terminal 1)

```powershell
cd backend
.\run.ps1
```

Wait for the message: "✅ Historical data generation complete!"

### Frontend Setup (Terminal 2)

```powershell
cd frontend
npm install
npm run dev
```

Then open: **http://localhost:3000**

---

## 📊 What You'll See

1. **Dashboard loads** with 4 businesses
2. **Stats cards** showing balance, net flow, alerts
3. **Cash flow chart** with 30 days of data
4. **Recent alerts** with severity indicators
5. **Live transactions** streaming every 5 seconds
6. **WebSocket status** showing "Live" in green

---

## 🎯 Try These Features

### Real-Time Updates
- Watch transactions appear every 5 seconds
- See alerts pop up when anomalies detected
- Monitor the "Live" indicator in header

### Alert Management
- Click an alert to mark it as read
- Click the checkmark to resolve
- Click X to delete

### Business Switching
- Use dropdown in header to switch businesses
- See different data for each business

### Refresh Data
- Click "Refresh" button to reload all data
- WebSocket stays connected

---

## 🔧 Troubleshooting

### Backend Not Starting
```powershell
# Make sure you're in the backend directory
cd backend

# Activate virtual environment manually
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run manually
python main.py
```

### Frontend Not Starting
```powershell
# Clear node modules and reinstall
cd frontend
Remove-Item -Recurse -Force node_modules
npm install
npm run dev
```

### WebSocket Not Connecting
1. Ensure backend is running on port 8000
2. Check browser console for errors
3. Verify firewall isn't blocking WebSocket
4. Check `.env` file has correct URLs

### Port Already in Use
Backend:
- Edit `backend/main.py`, change port from 8000 to 8001
- Update `frontend/.env` to match

Frontend:
- Edit `frontend/vite.config.js`, change port from 3000 to 3001

---

## 📁 Project Structure

```
real-time-financial-dashboard/
├── backend/               # FastAPI + Python
│   ├── main.py           # Entry point
│   ├── requirements.txt  # Dependencies
│   ├── .env             # Config
│   └── app/             # Application code
│       ├── controllers/ # API endpoints
│       ├── services/    # Business logic
│       ├── models/      # Database models
│       └── schemas/     # Pydantic schemas
│
└── frontend/             # React + Vite
    ├── src/
    │   ├── components/  # UI components
    │   ├── hooks/       # Custom hooks
    │   ├── services/    # API layer
    │   └── utils/       # Helpers
    ├── package.json
    └── vite.config.js
```

---

## 🎨 Features Overview

### Backend (Python FastAPI)
✅ Real-time transaction streaming (APScheduler)
✅ AI anomaly detection (Pandas)
✅ WebSocket live updates
✅ REST API (15+ endpoints)
✅ SQLite database
✅ Mock data generation

### Frontend (React + Vite)
✅ Real-time dashboard
✅ WebSocket integration
✅ Interactive charts (Recharts)
✅ Alert management
✅ Transaction feed
✅ Responsive design (Tailwind)

---

## 🧪 Testing the System

### 1. Check Backend Health
Open: http://127.0.0.1:8000/health

Should show:
```json
{
  "status": "healthy",
  "streaming_active": true,
  "websocket_connections": 0
}
```

### 2. Check API Docs
Open: http://127.0.0.1:8000/docs

Try the endpoints in Swagger UI

### 3. Test WebSocket
Open browser console on http://localhost:3000

Should see:
```
✅ WebSocket connected
```

### 4. Watch Live Data
Wait a few seconds - you should see:
- New transactions appearing
- Alerts popping up
- Stats updating
- Charts refreshing

---

## 📱 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| Frontend Dashboard | http://localhost:3000 | Main UI |
| Backend API | http://127.0.0.1:8000 | REST endpoints |
| API Documentation | http://127.0.0.1:8000/docs | Swagger UI |
| Health Check | http://127.0.0.1:8000/health | Server status |
| WebSocket | ws://127.0.0.1:8000/ws | Live updates |

---

## 💡 Tips

### Performance
- Backend generates 1 transaction every 5 seconds
- Frontend buffers last 50 transactions
- WebSocket auto-reconnects if disconnected
- Data refreshes on business switch

### Customization
- Edit `.env` files to change API URLs
- Modify `backend/app/core/config.py` for thresholds
- Update `frontend/tailwind.config.js` for colors
- Change `TRANSACTION_INTERVAL` to adjust frequency

### Mock Data
- 4 businesses with different profiles
- 30 days of historical data
- Random but realistic transactions
- Anomalies intentionally generated

---

## 🎯 Next Steps

1. **Customize** anomaly thresholds in backend `.env`
2. **Add** more chart types to frontend
3. **Implement** filtering and search
4. **Deploy** to cloud (Netlify + Heroku)
5. **Integrate** real bank APIs
6. **Add** user authentication
7. **Create** mobile app version

---

## 📖 Documentation

- Backend: `backend/README.md`
- Frontend: `frontend/README.md`
- API Reference: `backend/API_DOCS.md`
- Hackathon Summary: `HACKATHON_SUMMARY.md`

---

## 🆘 Need Help?

Check these files:
- `backend/QUICKSTART.md` - Backend setup help
- `backend/test_api.py` - Test backend
- `backend/test_websocket.py` - Test WebSocket
- Frontend console - Check for errors

---

**Built for the hackathon. Ready to demo! 🚀**
