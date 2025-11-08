# 🚀 STARTUP GUIDE - Real-Time Financial Dashboard

## ⚡ Fastest Way to Start (Copy & Paste)

### Option 1: PowerShell Scripts (Recommended)

**Terminal 1 - Backend:**
```powershell
cd C:\Code\real-time-financial-dashboard\backend
.\run.ps1
```

**Terminal 2 - Frontend:**
```powershell
cd C:\Code\real-time-financial-dashboard\frontend
.\run.ps1
```

**Then:** Open http://localhost:3000

---

## 📋 Step-by-Step Manual Setup

### Backend Setup (5 minutes)

1. **Open PowerShell Terminal 1**
2. **Navigate to backend:**
   ```powershell
   cd C:\Code\real-time-financial-dashboard\backend
   ```

3. **Create virtual environment:**
   ```powershell
   python -m venv venv
   ```

4. **Activate virtual environment:**
   ```powershell
   .\venv\Scripts\activate
   ```

5. **Install dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

6. **Start the server:**
   ```powershell
   python main.py
   ```

**✅ Success when you see:**
```
🚀 Starting Real-Time Financial Dashboard API...
✅ Database tables created
📊 Generating 30 days of historical data...
✅ Historical data generation complete!
💰 Generated expense: $...
INFO:     Uvicorn running on http://127.0.0.1:8000
```

---

### Frontend Setup (3 minutes)

1. **Open PowerShell Terminal 2**
2. **Navigate to frontend:**
   ```powershell
   cd C:\Code\real-time-financial-dashboard\frontend
   ```

3. **Install dependencies (first time only):**
   ```powershell
   npm install
   ```

4. **Start development server:**
   ```powershell
   npm run dev
   ```

**✅ Success when you see:**
```
  VITE v5.x.x  ready in xxx ms

  ➜  Local:   http://localhost:3000/
  ➜  Network: use --host to expose
```

---

## 🎯 What Should Happen

### Backend Terminal
- ✅ Database created
- ✅ 30 days of historical data generated (~350 transactions)
- ✅ Transaction streaming started
- ✅ New transaction every 5 seconds
- ✅ Alerts generated when anomalies detected

### Frontend Browser (http://localhost:3000)
- ✅ Dashboard loads
- ✅ 4 stat cards show data
- ✅ Cash flow chart displays
- ✅ Alerts list appears
- ✅ Recent transactions visible
- ✅ Green "Live" indicator in header
- ✅ New transactions appear every 5 seconds

---

## 🧪 Verify Everything Works

### 1. Check Backend Health
Open: http://127.0.0.1:8000/health

**Expected:**
```json
{
  "status": "healthy",
  "streaming_active": true,
  "websocket_connections": 1
}
```

### 2. Check API Documentation
Open: http://127.0.0.1:8000/docs

Should see Swagger UI with all endpoints

### 3. Check Frontend Dashboard
Open: http://localhost:3000

Should see:
- ✅ 4 stat cards with numbers
- ✅ Green "Live" status
- ✅ Cash flow chart
- ✅ Recent alerts
- ✅ Recent transactions

### 4. Test Real-Time Updates
Watch the dashboard for 10-15 seconds:
- ✅ New transactions appear at top of list
- ✅ Alerts pop up (orange/red cards)
- ✅ Stats update automatically

---

## 🐛 Troubleshooting

### Backend Issues

**Problem:** `ModuleNotFoundError: No module named 'fastapi'`
```powershell
# Make sure virtual environment is activated
.\venv\Scripts\activate
# Reinstall dependencies
pip install -r requirements.txt
```

**Problem:** Port 8000 already in use
```powershell
# Kill process on port 8000
netstat -ano | findstr :8000
# Then kill the PID shown
taskkill /PID <PID> /F
# Or change port in main.py
```

**Problem:** Database errors
```powershell
# Delete database and restart
Remove-Item financial_dashboard.db
python main.py
```

---

### Frontend Issues

**Problem:** `npm: command not found`
- Install Node.js from https://nodejs.org/
- Restart PowerShell
- Try again

**Problem:** Port 3000 already in use
- Edit `vite.config.js`, change port to 3001
- Or kill process on port 3000

**Problem:** Module not found errors
```powershell
# Clean install
Remove-Item -Recurse -Force node_modules
Remove-Item package-lock.json
npm install
```

**Problem:** WebSocket not connecting
- Verify backend is running on port 8000
- Check `.env` file has correct URLs
- Open browser console for errors

---

## 🎨 Demo Features to Show

### 1. Real-Time Streaming
- Point out transactions appearing every 5 seconds
- Show the "Live" indicator pulsing
- Highlight the WebSocket connection status

### 2. Anomaly Detection
- Wait for a large transaction (>$10K)
- Show the red/orange alert that appears
- Explain the recommended action

### 3. Alert Management
- Click an alert to mark as read
- Click checkmark to resolve
- Click X to delete

### 4. Business Switching
- Use dropdown to switch between businesses
- Show different data loads
- Explain each business has unique transactions

### 5. Dashboard Analytics
- Point out the 4 stat cards
- Explain the cash flow chart
- Show income (green) vs expenses (red)

---

## 📊 Sample Data Overview

### Businesses
1. **Tech Startup Inc** (BUS001) - $50,000 starting balance
2. **Local Coffee Shop** (BUS002) - $25,000 starting balance
3. **Consulting Firm LLC** (BUS003) - $75,000 starting balance
4. **E-commerce Store** (BUS004) - $100,000 starting balance

### Transaction Types
- **Income:** Sales, Services, Investment Income, Refunds
- **Expenses:** Rent, Utilities, Payroll, Supplies, Marketing, Travel, Software, Insurance

### Alert Types
- 🔴 **Critical** - Severe cash flow dips (>50%)
- 🟠 **High** - Large transactions, major anomalies
- 🟡 **Medium** - Category overspending
- 🔵 **Low** - Informational alerts

---

## 🔧 Configuration Options

### Adjust Transaction Frequency
Edit `backend/.env`:
```env
TRANSACTION_INTERVAL=5  # Change to 3 for faster, 10 for slower
```

### Adjust Anomaly Sensitivity
Edit `backend/.env`:
```env
ANOMALY_THRESHOLD=2.5         # Lower = more sensitive
LARGE_TRANSACTION_THRESHOLD=10000  # Lower = more alerts
CASH_FLOW_DIP_THRESHOLD=0.3   # Lower = more sensitive
```

### Change API URL
Edit `frontend/.env`:
```env
VITE_API_URL=http://127.0.0.1:8000
VITE_WS_URL=ws://127.0.0.1:8000/ws
```

---

## 📱 Access All Services

| What | URL | Purpose |
|------|-----|---------|
| 🎨 **Frontend Dashboard** | http://localhost:3000 | Main UI |
| 🔧 **Backend API** | http://127.0.0.1:8000 | REST API |
| 📖 **API Docs** | http://127.0.0.1:8000/docs | Swagger UI |
| ❤️ **Health Check** | http://127.0.0.1:8000/health | Status |
| 🔌 **WebSocket** | ws://127.0.0.1:8000/ws | Live updates |

---

## 🎯 Testing Commands

### Test Backend API
```powershell
cd backend
.\venv\Scripts\activate
python test_api.py
```

### Test WebSocket
```powershell
cd backend
.\venv\Scripts\activate
python test_websocket.py
```

### Check Linting (Frontend)
```powershell
cd frontend
npm run lint
```

### Build for Production
```powershell
# Frontend
cd frontend
npm run build

# Backend
cd backend
# Already production-ready!
```

---

## 💡 Pro Tips

1. **Keep both terminals visible** - Watch backend logs while using frontend
2. **Use two monitors** - Backend on one, frontend on other
3. **Check browser console** - Press F12 to see WebSocket messages
4. **Refresh data** - Click "Refresh" button to reload all data
5. **Watch the logs** - Backend shows every transaction and alert generated

---

## 🎓 What to Learn From This

### Backend Patterns
- FastAPI + SQLAlchemy ORM
- WebSocket real-time communication
- APScheduler for background tasks
- Pandas for data analysis
- Service-based architecture

### Frontend Patterns
- React hooks (useState, useEffect, useCallback)
- Custom WebSocket hook
- API service layer
- Component composition
- Real-time state updates

---

## 📚 Additional Resources

- **Backend README**: `backend/README.md`
- **Frontend README**: `frontend/README.md`
- **API Documentation**: `backend/API_DOCS.md`
- **Hackathon Summary**: `HACKATHON_SUMMARY.md`

---

## ✅ Checklist Before Demo

- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Both terminals visible
- [ ] Browser console open (F12)
- [ ] WebSocket shows "Live"
- [ ] Transactions streaming
- [ ] Alerts appearing
- [ ] Charts displaying data

---

## 🎬 Ready to Demo!

1. Show the dashboard loading
2. Point out real-time transactions
3. Explain anomaly detection
4. Demonstrate alert management
5. Switch between businesses
6. Show the cash flow chart
7. Highlight the "Live" indicator

**You're all set! Good luck! 🚀**
