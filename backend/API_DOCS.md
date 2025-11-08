# API Documentation - Real-Time Financial Dashboard

## Base URL
```
http://127.0.0.1:8000
```

## WebSocket URL
```
ws://127.0.0.1:8000/ws
```

---

## 📡 Core Endpoints

### Health Check
```http
GET /health
```

**Response:**
```json
{
  "status": "healthy",
  "streaming_active": true,
  "websocket_connections": 2
}
```

### Root Information
```http
GET /
```

**Response:**
```json
{
  "message": "Real-Time Financial Dashboard API",
  "version": "1.0.0",
  "status": "running",
  "features": [...]
}
```

---

## 🏢 Business Endpoints

### List All Businesses
```http
GET /api/v1/businesses
```

**Response:**
```json
{
  "count": 4,
  "businesses": [
    {
      "business_id": "BUS001",
      "business_name": "Tech Startup Inc",
      "last_transaction": "2025-11-07T10:30:00",
      "transaction_count": 450
    }
  ]
}
```

---

## 💰 Transaction Endpoints

### Create Transaction
```http
POST /api/v1/transactions
Content-Type: application/json

{
  "business_id": "BUS001",
  "business_name": "Tech Startup Inc",
  "transaction_type": "expense",
  "amount": 1500.50,
  "category": "Marketing",
  "description": "Google Ads Campaign",
  "merchant": "Google Ads",
  "account_balance": 48500.00
}
```

**Response:** `TransactionResponse` (201 Created)

### Get Transactions
```http
GET /api/v1/transactions?business_id=BUS001&limit=10&skip=0
```

**Query Parameters:**
- `business_id` (optional): Filter by business
- `transaction_type` (optional): `income` or `expense`
- `limit` (default: 100, max: 500): Number of results
- `skip` (default: 0): Pagination offset

**Response:**
```json
[
  {
    "id": 123,
    "business_id": "BUS001",
    "business_name": "Tech Startup Inc",
    "transaction_type": "expense",
    "amount": 1500.50,
    "category": "Marketing",
    "description": "Google Ads Campaign",
    "merchant": "Google Ads",
    "timestamp": "2025-11-07T10:30:00",
    "account_balance": 48500.00,
    "created_at": "2025-11-07T10:30:00"
  }
]
```

### Get Single Transaction
```http
GET /api/v1/transactions/{transaction_id}
```

**Response:** `TransactionResponse`

---

## ⚠️ Alert Endpoints

### Get Alerts
```http
GET /api/v1/alerts?business_id=BUS001&severity=high&is_read=false
```

**Query Parameters:**
- `business_id` (optional): Filter by business
- `severity` (optional): `low`, `medium`, `high`, `critical`
- `is_read` (optional): `true` or `false`
- `is_resolved` (optional): `true` or `false`
- `limit` (default: 100, max: 500)
- `skip` (default: 0)

**Response:**
```json
[
  {
    "id": 45,
    "business_id": "BUS001",
    "business_name": "Tech Startup Inc",
    "alert_type": "large_transaction",
    "severity": "high",
    "title": "Large Expense Detected",
    "description": "A large expense of $12,000.00 was detected...",
    "recommended_action": "Consider: 1) Review vendor contract...",
    "detected_at": "2025-11-07T10:30:00",
    "is_read": false,
    "is_resolved": false,
    "resolved_at": null,
    "transaction_id": 123,
    "amount": 12000.00,
    "metadata_json": "{\"category\": \"Marketing\"}"
  }
]
```

### Get Single Alert
```http
GET /api/v1/alerts/{alert_id}
```

**Response:** `AlertResponse`

### Update Alert
```http
PATCH /api/v1/alerts/{alert_id}
Content-Type: application/json

{
  "is_read": true,
  "is_resolved": false
}
```

**Response:** `AlertResponse` (updated)

### Delete Alert
```http
DELETE /api/v1/alerts/{alert_id}
```

**Response:**
```json
{
  "message": "Alert deleted successfully"
}
```

---

## 📊 Analytics Endpoints

### Dashboard Statistics
```http
GET /api/v1/analytics/dashboard/{business_id}
```

**Example:** `GET /api/v1/analytics/dashboard/BUS001`

**Response:**
```json
{
  "current_balance": 48500.00,
  "total_alerts": 23,
  "unread_alerts": 5,
  "critical_alerts": 2,
  "today_income": 5000.00,
  "today_expenses": 3200.00,
  "week_income": 35000.00,
  "week_expenses": 28000.00,
  "month_income": 145000.00,
  "month_expenses": 98000.00,
  "recent_transactions_count": 89
}
```

### Cash Flow Trend
```http
GET /api/v1/analytics/cash-flow/{business_id}?days=30
```

**Query Parameters:**
- `days` (default: 30, range: 1-365): Number of days to analyze

**Response:**
```json
{
  "business_id": "BUS001",
  "period_days": 30,
  "data": [
    {
      "date": "2025-10-08",
      "income": 4500.00,
      "expenses": 3200.00,
      "balance": 48500.00,
      "net_flow": 1300.00
    }
  ]
}
```

### Category Breakdown
```http
GET /api/v1/analytics/category-breakdown/{business_id}?transaction_type=expense&days=30
```

**Query Parameters:**
- `transaction_type` (default: `expense`): `income` or `expense`
- `days` (default: 30, range: 1-365)

**Response:**
```json
{
  "business_id": "BUS001",
  "transaction_type": "expense",
  "period_days": 30,
  "total_amount": 98000.00,
  "breakdown": [
    {
      "category": "Payroll",
      "total": 45000.00,
      "count": 12,
      "percentage": 45.92
    },
    {
      "category": "Rent",
      "total": 15000.00,
      "count": 1,
      "percentage": 15.31
    }
  ]
}
```

### Recent Alerts
```http
GET /api/v1/analytics/recent-alerts/{business_id}?limit=10
```

**Query Parameters:**
- `limit` (default: 10, max: 50)

**Response:**
```json
{
  "business_id": "BUS001",
  "count": 5,
  "alerts": [...]
}
```

---

## 🔌 WebSocket Protocol

### Connection
```javascript
const ws = new WebSocket('ws://127.0.0.1:8000/ws');
```

### Message Types

#### Connection Confirmation
```json
{
  "type": "connection",
  "message": "Connected to Real-Time Financial Dashboard",
  "timestamp": "2025-11-07T10:30:00"
}
```

#### Transaction Update
```json
{
  "type": "transaction",
  "data": {
    "id": 123,
    "business_id": "BUS001",
    "business_name": "Tech Startup Inc",
    "transaction_type": "expense",
    "amount": 1500.50,
    "category": "Marketing",
    "merchant": "Google Ads",
    "timestamp": "2025-11-07T10:30:00",
    "account_balance": 48500.00
  }
}
```

#### Alert Notification
```json
{
  "type": "alert",
  "data": {
    "id": 45,
    "business_id": "BUS001",
    "business_name": "Tech Startup Inc",
    "alert_type": "large_transaction",
    "severity": "high",
    "title": "Large Expense Detected",
    "description": "...",
    "recommended_action": "...",
    "detected_at": "2025-11-07T10:30:00",
    "amount": 12000.00
  }
}
```

### Example Client
```javascript
const ws = new WebSocket('ws://127.0.0.1:8000/ws');

ws.onopen = () => {
  console.log('Connected to dashboard');
};

ws.onmessage = (event) => {
  const data = JSON.parse(event.data);
  
  switch(data.type) {
    case 'transaction':
      console.log('New transaction:', data.data);
      // Update UI with transaction
      break;
    
    case 'alert':
      console.log('New alert:', data.data);
      // Show alert notification
      break;
    
    case 'connection':
      console.log(data.message);
      break;
  }
};

ws.onerror = (error) => {
  console.error('WebSocket error:', error);
};

ws.onclose = () => {
  console.log('Disconnected');
};
```

---

## 🎯 Alert Types

### large_transaction
Transaction amount exceeds threshold ($10,000 default)

**Severity:** `high`

### anomaly
Statistical anomaly detected (z-score > 2.5σ)

**Severity:** `medium`, `high`, or `critical` (based on z-score)

### cash_flow_dip
Account balance dropped >30% from recent average

**Severity:** `high` or `critical`

### threshold_breach
Category spending significantly higher than usual (2.5x normal)

**Severity:** `medium`

---

## 🔧 Configuration

Anomaly detection thresholds can be configured in `.env`:

```env
ANOMALY_THRESHOLD=2.5              # Standard deviations
LARGE_TRANSACTION_THRESHOLD=10000  # Dollar amount
CASH_FLOW_DIP_THRESHOLD=0.3        # 30% drop
```

---

## 📝 Data Models

### Transaction Type
- `income`: Money coming in
- `expense`: Money going out

### Severity Levels
- `low`: Informational
- `medium`: Worth noting
- `high`: Requires attention
- `critical`: Urgent action needed

### Alert Types
- `large_transaction`
- `anomaly`
- `cash_flow_dip`
- `threshold_breach`

---

## 🧪 Testing

### Using cURL
```bash
# Get dashboard stats
curl http://127.0.0.1:8000/api/v1/analytics/dashboard/BUS001

# Get transactions
curl http://127.0.0.1:8000/api/v1/transactions?business_id=BUS001&limit=5

# Get unread alerts
curl http://127.0.0.1:8000/api/v1/alerts?is_read=false

# Mark alert as read
curl -X PATCH http://127.0.0.1:8000/api/v1/alerts/1 \
  -H "Content-Type: application/json" \
  -d '{"is_read": true}'
```

### Using Python
```python
import requests

# Get dashboard
response = requests.get('http://127.0.0.1:8000/api/v1/analytics/dashboard/BUS001')
print(response.json())

# Get alerts
response = requests.get('http://127.0.0.1:8000/api/v1/alerts?business_id=BUS001')
alerts = response.json()
```

---

## 📖 Interactive Documentation

Visit http://127.0.0.1:8000/docs for Swagger UI with:
- All endpoints documented
- Try-it-out functionality
- Request/response schemas
- Example values
