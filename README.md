# Real-Time Financial Dashboard

## 🎯 Hackathon Project

An AI-powered analytics and alerting dashboard that aggregates transaction data in real-time, detects financial anomalies, and prompts businesses with recommended actions.

**Built with:** FastAPI + React + Vite + Tailwind CSS + Pandas + WebSockets

---

## 🚀 Quick Start (2 Terminals)

### Terminal 1: Backend
```powershell
cd backend
.\run.ps1
```

### Terminal 2: Frontend
```powershell
cd frontend
npm install
npm run dev
```

**Then open:** http://localhost:3000

📖 **Detailed guide:** See `QUICKSTART.md`

---

## ✨ What You Get

### Backend (Python + FastAPI)
✅ Real-time transaction streaming (every 5 seconds)
✅ AI-powered anomaly detection (Pandas)
✅ WebSocket live updates
✅ 15+ REST API endpoints
✅ SQLite database (zero setup)
✅ Mock data generation (30 days)

### Frontend (React + Vite)
✅ Beautiful dashboard with live stats
✅ WebSocket real-time updates
✅ Interactive charts (Recharts)
✅ Alert management system
✅ Transaction feed
✅ Responsive design (Tailwind CSS)

---

## 📁 Project Structure

```
real-time-financial-dashboard/
├── backend/                    # FastAPI Backend
│   ├── main.py                # Entry point
│   ├── requirements.txt       # Python dependencies
│   ├── .env                   # Configuration
│   ├── run.ps1               # Setup script
│   └── app/
│       ├── controllers/       # API endpoints
│       ├── services/          # Business logic
│       │   ├── anomaly_service.py      # AI detection
│       │   ├── streaming_service.py    # Mock data
│       │   └── websocket_service.py    # WebSocket
│       ├── models/            # Database models
│       └── schemas/           # Pydantic schemas
│
└── frontend/                  # React Frontend
    ├── src/
    │   ├── components/        # UI components
    │   │   ├── Header.jsx
    │   │   ├── DashboardStats.jsx
    │   │   ├── CashFlowChart.jsx
    │   │   ├── AlertList.jsx
    │   │   └── TransactionList.jsx
    │   ├── hooks/
    │   │   └── useWebSocket.js    # WebSocket hook
    │   ├── services/
    │   │   └── api.js             # API client
    │   ├── utils/
    │   │   └── formatters.js      # Utilities
    │   ├── App.jsx                # Main app
    │   └── main.jsx               # Entry point
    ├── package.json
    ├── vite.config.js
    └── run.ps1                # Setup script
```

---

## 🎨 Features Showcase

### 1. Real-Time Transaction Streaming
- Mock transactions generated every 5 seconds
- 4 businesses with realistic patterns
- Income and expense transactions
- Automatic balance updates

### 2. AI Anomaly Detection
**4 Detection Types:**
- 🔴 **Large Transactions**: >$10,000
- 🟠 **Statistical Anomalies**: Z-score >2.5σ
- 🟡 **Cash Flow Dips**: >30% balance drop
- 🔵 **Category Anomalies**: 2.5x normal spending

### 3. Intelligent Alerts
Each alert includes:
- Severity level (low/medium/high/critical)
- Clear description
- **Recommended actions**
- Supporting metadata

### 4. Interactive Dashboard
- Current balance
- Net cash flow
- Active alerts count
- Income trends
- Cash flow chart (30 days)
- Transaction feed

---

## 📡 Access Points

| Service | URL | Purpose |
|---------|-----|---------|
| **Frontend** | http://localhost:3000 | Main dashboard |
| **Backend API** | http://127.0.0.1:8000 | REST endpoints |
| **API Docs** | http://127.0.0.1:8000/docs | Swagger UI |
| **Health** | http://127.0.0.1:8000/health | Status check |
| **WebSocket** | ws://127.0.0.1:8000/ws | Live updates |

---

## 🧪 Testing

### Backend Tests
```powershell
cd backend
.\venv\Scripts\activate
python test_api.py          # Test REST API
python test_websocket.py    # Test WebSocket
```

### Manual Testing
1. Open http://localhost:3000
2. Watch transactions appear every 5 seconds
3. Click alerts to mark as read
4. Switch businesses in dropdown
5. Check WebSocket status (green = live)

---

## 💡 Mock Data

### Businesses
- **BUS001**: Tech Startup Inc ($50K balance)
- **BUS002**: Local Coffee Shop ($25K)
- **BUS003**: Consulting Firm LLC ($75K)
- **BUS004**: E-commerce Store ($100K)

### Transaction Categories
**Expenses:** Rent, Utilities, Payroll, Supplies, Marketing, Travel, Software
**Income:** Sales, Services, Investment, Refunds

### Anomaly Triggers
- 5% of expenses are >$8K (triggers large transaction alert)
- Random spikes create statistical anomalies
- Occasional large expenses cause cash flow dips
- Category spending variations trigger threshold alerts

---

## 🎯 Hackathon Objectives ✅

| Objective | Status | Implementation |
|-----------|--------|----------------|
| Real-time data aggregation | ✅ | APScheduler + WebSocket |
| Detect anomalies & dips | ✅ | Pandas statistical analysis |
| Explainable insights | ✅ | Contextual descriptions |
| Recommended actions | ✅ | Smart recommendations |
| Intuitive dashboard | ✅ | React + Tailwind UI |
| Modular architecture | ✅ | Service-based design |

---

## 🔧 Configuration

### Backend (.env)
```env
USE_SQLITE=True
ANOMALY_THRESHOLD=2.5
LARGE_TRANSACTION_THRESHOLD=10000
CASH_FLOW_DIP_THRESHOLD=0.3
TRANSACTION_INTERVAL=5
```

### Frontend (.env)
```env
VITE_API_URL=http://127.0.0.1:8000
VITE_WS_URL=ws://127.0.0.1:8000/ws
```

---

## 📚 Documentation

- **QUICKSTART.md** - Setup guide
- **backend/README.md** - Backend details
- **backend/API_DOCS.md** - API reference
- **frontend/README.md** - Frontend guide
- **HACKATHON_SUMMARY.md** - Project summary

---

## 🚀 Tech Stack

### Backend
- **FastAPI** - Modern web framework
- **SQLAlchemy** - ORM
- **Pandas** - Data analysis
- **APScheduler** - Task scheduling
- **WebSockets** - Real-time communication
- **PostgreSQL/SQLite** - Database

### Frontend
- **React 18** - UI library
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Recharts** - Charts
- **Lucide React** - Icons

---

## 🎓 Key Learnings

1. **Real-time streaming** enhances user engagement
2. **Statistical anomaly detection** catches unusual patterns
3. **WebSocket** enables instant updates
4. **Explainability** builds trust in AI
5. **Mock data quality** impacts demo success

---

## 🔮 Future Enhancements

- Machine learning predictions (LSTM)
- Custom alert rules
- Email/SMS notifications
- Advanced forecasting
- Real bank API integration
- Mobile app
- Multi-tenancy
- PDF/Excel reports

---

## 📄 License

MIT License - Hackathon Project

---

## 🎯 Quick Commands

```powershell
# Backend
cd backend
.\run.ps1                    # Setup and run

# Frontend
cd frontend
npm install && npm run dev   # Install and run

# Testing
python backend/test_api.py        # Test API
python backend/test_websocket.py  # Test WebSocket
```

---

**Built for the hackathon. Ready for production! 🚀**

**Empowering SMEs with proactive financial intelligence.**

## 🎨 Features Implemented

### Backend (FastAPI + Python)

✅ **Real-Time Transaction Streaming**
- APScheduler generates mock transactions every 5 seconds
- 4 mock businesses with realistic transaction patterns
- 30 days of historical data generated on startup

✅ **AI-Powered Anomaly Detection**
- Statistical analysis using pandas
- Detects: Cash flow dips, large transactions, spending anomalies
- Z-score based anomaly detection (>2.5 standard deviations)
- Contextual recommendations for each alert

✅ **WebSocket Live Updates**
- Real-time transaction streaming
- Instant alert notifications
- Connection management

✅ **RESTful API Endpoints**
- Transaction management
- Alert management (CRUD operations)
- Dashboard analytics
- Cash flow trends
- Category breakdowns

✅ **Database Support**
- PostgreSQL for production
- SQLite for development (default)
- SQLAlchemy ORM

### Key Endpoints

- `GET /api/v1/analytics/dashboard/{business_id}` - Dashboard stats
- `GET /api/v1/analytics/cash-flow/{business_id}` - Trend data
- `GET /api/v1/alerts` - Get alerts (filterable)
- `GET /api/v1/transactions` - Get transactions
- `GET /api/v1/businesses` - List all businesses
- `WS /ws` - WebSocket for real-time updates

## 🏗️ Architecture

```
┌─────────────┐         ┌──────────────────┐         ┌──────────────┐
│   Frontend  │ ◄─────► │   FastAPI Backend│ ◄─────► │  PostgreSQL  │
│  (React +   │  REST   │   + WebSocket    │   ORM   │  / SQLite    │
│   WebSocket)│         │                  │         │              │
└─────────────┘         └──────────────────┘         └──────────────┘
                               │
                               │
                        ┌──────▼──────┐
                        │  APScheduler│
                        │  (Mock Data)│
                        └─────────────┘
                               │
                        ┌──────▼──────┐
                        │   Pandas    │
                        │  Anomaly    │
                        │  Detection  │
                        └─────────────┘
```

## 📊 Anomaly Detection Types

1. **Large Transactions**: > $10,000
2. **Statistical Anomalies**: Z-score > 2.5σ
3. **Cash Flow Dips**: > 30% balance drop
4. **Category Anomalies**: 2.5x normal spending

Each alert includes:
- Severity (low, medium, high, critical)
- Explainable insights
- Recommended actions

## 🧪 Testing

### View API Documentation
Navigate to http://127.0.0.1:8000/docs

### Test WebSocket (JavaScript)
```javascript
const ws = new WebSocket('ws://127.0.0.1:8000/ws');
ws.onmessage = (e) => console.log(JSON.parse(e.data));
```

### Sample Business IDs
- BUS001 - Tech Startup Inc
- BUS002 - Local Coffee Shop
- BUS003 - Consulting Firm LLC
- BUS004 - E-commerce Store

## 🎯 Hackathon Objectives Met

✅ Aggregate and analyze transactional data in near real-time
✅ Detect anomalies, spikes, and dips in cash flow
✅ Provide explainable insights with suggested user actions
✅ WebSocket for live alerts and trends
✅ Maintain modular, easily extendable architecture
✅ Mock data for demonstration

## 🔧 Tech Stack

| Layer | Technology |
|-------|------------|
| Backend | Python, FastAPI |
| Database | PostgreSQL / SQLite |
| Anomaly Detection | Pandas, NumPy |
| Streaming | APScheduler |
| Real-Time | WebSockets |
| ORM | SQLAlchemy |

## 📝 Configuration

Edit `.env` to customize:
- Database settings
- Anomaly detection thresholds
- Transaction generation interval

## 🚦 Next Steps for Frontend

The backend provides all necessary endpoints. Frontend should:

1. Connect to WebSocket at `ws://127.0.0.1:8000/ws`
2. Display real-time transactions and alerts
3. Fetch dashboard data from analytics endpoints
4. Visualize cash flow trends with Recharts/Chart.js
5. Show alert notifications with severity indicators
6. Allow users to mark alerts as read/resolved

## 📄 License

MIT License - Hackathon Project
