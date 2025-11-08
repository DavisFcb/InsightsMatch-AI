# Quick Start Guide

## 🚀 Start the Backend Server

### Option 1: Using PowerShell Script (Recommended)
```powershell
cd backend
.\run.ps1
```

This will automatically:
- Create virtual environment
- Install dependencies
- Create .env file
- Start the server

### Option 2: Manual Setup
```powershell
cd backend
python -m venv venv
.\venv\Scripts\activate
pip install -r requirements.txt
python main.py
```

## 🧪 Test the API

Once the server is running, in a new terminal:

```powershell
cd backend
.\venv\Scripts\activate
python test_api.py
```

## 🌐 Access Points

- **API**: http://127.0.0.1:8000
- **Swagger Docs**: http://127.0.0.1:8000/docs
- **Health Check**: http://127.0.0.1:8000/health
- **WebSocket**: ws://127.0.0.1:8000/ws

## 📊 Available Businesses

- **BUS001** - Tech Startup Inc
- **BUS002** - Local Coffee Shop
- **BUS003** - Consulting Firm LLC
- **BUS004** - E-commerce Store

## 🔑 Key Endpoints

### Dashboard
```
GET /api/v1/analytics/dashboard/BUS001
```

### Transactions
```
GET /api/v1/transactions?business_id=BUS001&limit=10
```

### Alerts
```
GET /api/v1/alerts?business_id=BUS001&severity=high
```

### Cash Flow Trend
```
GET /api/v1/analytics/cash-flow/BUS001?days=30
```

## 💡 What's Happening

When you start the server:
1. ✅ Database tables are created
2. ✅ 30 days of historical data is generated
3. ✅ Transaction streaming starts (every 5 seconds)
4. ✅ Anomaly detection runs on each transaction
5. ✅ WebSocket broadcasts live updates

## 🐛 Troubleshooting

### Port Already in Use
```powershell
# Change port in main.py, line at bottom:
uvicorn.run(app, host="127.0.0.1", port=8001)
```

### Module Not Found
```powershell
pip install -r requirements.txt
```

### Database Errors
The app uses SQLite by default (no setup needed). Check `.env`:
```
USE_SQLITE=True
```

## 📖 Learn More

See `README.md` for complete documentation.
