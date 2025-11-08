# Real-Time Financial Dashboard - Backend

## 🎯 Overview

An AI-powered analytics and alerting dashboard that aggregates transaction data in real-time, detects financial anomalies (cash flow dips, large transactions, threshold breaches), and prompts businesses with recommended actions.

Built for hackathon to empower SMEs and financial institutions to move from reactive monitoring to proactive decision-making.

## ✨ Features

- **Real-Time Transaction Streaming**: Mock transactions generated every 5 seconds using APScheduler
- **AI-Powered Anomaly Detection**: Statistical analysis using pandas to detect:
  - Cash flow dips (30%+ drops)
  - Large transactions (>$10,000)
  - Statistical anomalies (z-score > 2.5)
  - Category spending anomalies
- **WebSocket Live Updates**: Real-time alerts and transactions streamed to frontend
- **RESTful API**: Comprehensive endpoints for analytics, alerts, and transactions
- **Smart Recommendations**: Contextual action recommendations for each alert
- **Dashboard Analytics**: Cash flow trends, category breakdowns, statistics

## 🏗️ Architecture

```
backend/
├── main.py                          # FastAPI app with WebSocket support
├── requirements.txt                 # Python dependencies
├── app/
│   ├── controllers/
│   │   ├── analytics_controller.py  # Analytics & transaction endpoints
│   │   └── money_mule_controller.py # Legacy endpoints
│   ├── core/
│   │   ├── config.py               # Configuration & settings
│   │   └── database.py             # SQLAlchemy setup
│   ├── models/
│   │   ├── transaction.py          # Transaction & Alert models
│   │   └── money_mule.py           # Legacy model
│   ├── schemas/
│   │   └── transaction.py          # Pydantic schemas
│   └── services/
│       ├── anomaly_service.py      # AI anomaly detection
│       ├── streaming_service.py    # Mock transaction generator
│       └── websocket_service.py    # WebSocket manager
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- pip

### Installation

1. **Clone and navigate to backend**:
   ```bash
   cd backend
   ```

2. **Create virtual environment**:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate  # Windows
   # source venv/bin/activate  # Linux/Mac
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**:
   ```bash
   copy .env.example .env
   ```
   
   For quick start, use SQLite (default in .env.example):
   ```
   USE_SQLITE=True
   ```

5. **Run the application**:
   ```bash
   python main.py
   ```

   Or with uvicorn:
   ```bash
   uvicorn main:app --reload
   ```

The API will start at `http://127.0.0.1:8000`

## 📡 API Endpoints

### Core Endpoints

- `GET /` - API information
- `GET /health` - Health check with streaming status
- `WS /ws` - WebSocket connection for real-time updates

### Analytics

- `GET /api/v1/analytics/dashboard/{business_id}` - Dashboard statistics
- `GET /api/v1/analytics/cash-flow/{business_id}` - Cash flow trend data
- `GET /api/v1/analytics/category-breakdown/{business_id}` - Category spending breakdown
- `GET /api/v1/businesses` - List all businesses

### Transactions

- `POST /api/v1/transactions` - Create transaction (triggers anomaly detection)
- `GET /api/v1/transactions` - Get transactions (filterable)
- `GET /api/v1/transactions/{id}` - Get specific transaction

### Alerts

- `GET /api/v1/alerts` - Get alerts (filterable by severity, status)
- `GET /api/v1/alerts/{id}` - Get specific alert
- `PATCH /api/v1/alerts/{id}` - Update alert status (mark read/resolved)
- `DELETE /api/v1/alerts/{id}` - Delete alert

## 🧪 Testing the API

### Using Swagger UI

Navigate to `http://127.0.0.1:8000/docs` for interactive API documentation.

### Example Requests

**Get Dashboard Stats**:
```bash
curl http://127.0.0.1:8000/api/v1/analytics/dashboard/BUS001
```

**Get All Alerts**:
```bash
curl http://127.0.0.1:8000/api/v1/alerts?business_id=BUS001
```

**WebSocket Connection** (JavaScript):
```javascript
const ws = new WebSocket('ws://127.0.0.1:8000/ws');

ws.onmessage = (event) => {
    const data = JSON.parse(event.data);
    if (data.type === 'transaction') {
        console.log('New transaction:', data.data);
    } else if (data.type === 'alert') {
        console.log('New alert:', data.data);
    }
};
```

## 🤖 Anomaly Detection

The system uses statistical analysis to detect 4 types of anomalies:

1. **Large Transactions**: Amounts exceeding $10,000
2. **Statistical Anomalies**: Z-score > 2.5 standard deviations from mean
3. **Cash Flow Dips**: Balance drops > 30% from recent average
4. **Category Anomalies**: Spending 2.5x higher than category average

Each alert includes:
- Severity level (low, medium, high, critical)
- Description with context
- Recommended actions
- Metadata for explainability

## 📊 Mock Data

The system automatically generates:
- 30 days of historical transactions on startup
- New transactions every 5 seconds while running
- 4 mock businesses:
  - Tech Startup Inc (BUS001)
  - Local Coffee Shop (BUS002)
  - Consulting Firm LLC (BUS003)
  - E-commerce Store (BUS004)

## ⚙️ Configuration

Edit `.env` to customize:

```env
# Anomaly detection sensitivity
ANOMALY_THRESHOLD=2.5              # Standard deviations
LARGE_TRANSACTION_THRESHOLD=10000  # Dollar amount
CASH_FLOW_DIP_THRESHOLD=0.3       # 30% drop

# Transaction generation rate
TRANSACTION_INTERVAL=5             # Seconds between transactions
```

## 🗄️ Database Options

### SQLite (Development - Default)
```env
USE_SQLITE=True
```

### PostgreSQL (Production)
```env
USE_SQLITE=False
DB_SERVER=localhost
DB_PORT=5432
DB_NAME=financial_dashboard
DB_USER=postgres
DB_PASSWORD=your_password
```

## 🔧 Tech Stack

- **FastAPI**: Modern, fast web framework
- **SQLAlchemy**: ORM for database operations
- **Pandas**: Data analysis and anomaly detection
- **NumPy**: Numerical computations
- **APScheduler**: Background task scheduling
- **WebSockets**: Real-time communication
- **PostgreSQL/SQLite**: Data persistence

## 📝 Project Status

✅ Real-time transaction streaming
✅ Anomaly detection with AI
✅ WebSocket live updates
✅ RESTful API
✅ Dashboard analytics
✅ Mock data generation
✅ SQLite & PostgreSQL support

## 🎓 Learning Resources

- FastAPI Docs: https://fastapi.tiangolo.com/
- SQLAlchemy: https://docs.sqlalchemy.org/
- Pandas: https://pandas.pydata.org/docs/
- WebSocket Protocol: https://websockets.readthedocs.io/

## 📄 License

Hackathon Project - MIT License
