# Real-Time Financial Dashboard - Frontend

## 🎨 Overview

A modern React dashboard built with Vite, Tailwind CSS, and Recharts for visualizing real-time financial data, anomaly alerts, and transaction streams.

## ✨ Features

- **Real-Time Updates**: WebSocket connection for live transaction and alert streaming
- **Interactive Dashboard**: Beautiful stats cards with key metrics
- **Cash Flow Visualization**: Area charts showing income, expenses, and balance trends
- **Alert Management**: View, mark as read, resolve, and delete alerts
- **Transaction Feed**: Live transaction list with filtering
- **Responsive Design**: Mobile-friendly Tailwind CSS layout
- **Business Switching**: Support for multiple businesses

## 🏗️ Tech Stack

- **React 18**: Modern React with hooks
- **Vite**: Lightning-fast build tool
- **Tailwind CSS**: Utility-first styling
- **Recharts**: Beautiful, responsive charts
- **Lucide React**: Modern icon library
- **WebSocket API**: Real-time communication

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies
npm install

# Start development server
npm run dev
```

The app will be available at `http://localhost:3000`

### Build for Production

```bash
npm run build
npm run preview
```

## 📁 Project Structure

```
frontend/
├── src/
│   ├── components/
│   │   ├── Header.jsx              # App header with business selector
│   │   ├── DashboardStats.jsx      # Stats cards component
│   │   ├── CashFlowChart.jsx       # Recharts area chart
│   │   ├── AlertList.jsx           # Alert cards and management
│   │   └── TransactionList.jsx     # Transaction feed
│   ├── hooks/
│   │   └── useWebSocket.js         # WebSocket connection hook
│   ├── services/
│   │   └── api.js                  # API service layer
│   ├── utils/
│   │   └── formatters.js           # Formatting utilities
│   ├── App.jsx                     # Main app component
│   ├── main.jsx                    # React entry point
│   └── index.css                   # Global styles + Tailwind
├── index.html
├── package.json
├── vite.config.js
├── tailwind.config.js
└── postcss.config.js
```

## 🔌 WebSocket Integration

The dashboard automatically connects to the backend WebSocket server:

```javascript
// Configured in src/services/api.js
const WS_URL = 'ws://127.0.0.1:8000/ws';
```

Messages received:
- `type: 'transaction'` - New transaction data
- `type: 'alert'` - New alert notification
- `type: 'connection'` - Connection status

## 🎯 Key Components

### DashboardStats
Displays 4 key metrics:
- Current Balance
- Today's Net Flow
- Active Alerts
- Week's Income

### CashFlowChart
Recharts area chart showing:
- Income (green)
- Expenses (red)
- Account Balance (blue)

### AlertList
Alert cards with:
- Severity indicators (low, medium, high, critical)
- Recommended actions
- Mark as read/resolved
- Delete functionality

### TransactionList
Real-time transaction feed with:
- Income/expense indicators
- Category and merchant info
- Amount and timestamp
- Auto-updates via WebSocket

## ⚙️ Configuration

### Environment Variables

Create `.env` file:

```env
VITE_API_URL=http://127.0.0.1:8000
VITE_WS_URL=ws://127.0.0.1:8000/ws
```

### API Proxy

Vite is configured to proxy API requests:

```javascript
// vite.config.js
proxy: {
  '/api': {
    target: 'http://127.0.0.1:8000',
    changeOrigin: true,
  },
}
```

## 🎨 Styling

### Tailwind CSS Classes

Custom utilities defined in `tailwind.config.js`:
- Primary color palette
- Responsive breakpoints
- Custom animations

### Animations

```css
.animate-slide-in    /* Slide in from top */
.animate-pulse-ring  /* Pulsing ring effect */
```

## 📊 Data Flow

```
Backend WebSocket → useWebSocket Hook → App State → Components
Backend REST API → api.js → App State → Components
```

## 🧪 Testing

### Manual Testing

1. Start backend: `cd backend && python main.py`
2. Start frontend: `cd frontend && npm run dev`
3. Open `http://localhost:3000`
4. Watch for live transactions every 5 seconds
5. Test alert interactions (mark read, resolve, delete)
6. Switch between businesses
7. Check WebSocket connection status

### Expected Behavior

- Stats update in real-time
- New transactions appear at top of list
- Alerts show with unread indicator
- Charts update smoothly
- Connection status shows green when live

## 🔧 Customization

### Change Colors

Edit `tailwind.config.js`:
```javascript
theme: {
  extend: {
    colors: {
      primary: { /* your colors */ }
    }
  }
}
```

### Add New Chart Types

Import from Recharts:
```javascript
import { BarChart, LineChart, PieChart } from 'recharts';
```

### Customize Alert Severity

Edit `src/utils/formatters.js`:
```javascript
export const getSeverityColor = (severity) => {
  // Add your custom severity levels
};
```

## 📝 API Integration

All API calls are in `src/services/api.js`:

```javascript
// Get dashboard stats
const stats = await api.getDashboardStats('BUS001');

// Get transactions
const txns = await api.getTransactions({ 
  business_id: 'BUS001', 
  limit: 50 
});

// Update alert
await api.updateAlert(alertId, { is_read: true });
```

## 🚀 Deployment

### Build for Production

```bash
npm run build
```

Outputs to `dist/` directory.

### Deploy to Netlify

1. Connect your GitHub repository
2. Set build command: `npm run build`
3. Set publish directory: `dist`
4. Add environment variables

### Deploy to Vercel

```bash
npm install -g vercel
vercel
```

## 📈 Performance

- Vite provides instant HMR (Hot Module Replacement)
- Code splitting for optimal bundle size
- Lazy loading for route components
- Optimized WebSocket reconnection logic
- Efficient React state updates

## 🐛 Troubleshooting

### WebSocket Won't Connect
```javascript
// Check WS_URL in src/services/api.js
// Ensure backend is running on port 8000
```

### CORS Errors
```javascript
// Backend should have CORS enabled for your frontend URL
// Check backend main.py CORS configuration
```

### Charts Not Rendering
```bash
# Reinstall recharts
npm uninstall recharts
npm install recharts@^2.10.3
```

## 📖 Learn More

- [React Documentation](https://react.dev/)
- [Vite Guide](https://vitejs.dev/guide/)
- [Tailwind CSS](https://tailwindcss.com/docs)
- [Recharts Examples](https://recharts.org/en-US/examples)
- [WebSocket API](https://developer.mozilla.org/en-US/docs/Web/API/WebSocket)

## 🎓 Component Examples

### Using the WebSocket Hook

```javascript
import { useWebSocket } from './hooks/useWebSocket';

const { isConnected, send } = useWebSocket((message) => {
  console.log('Received:', message);
});
```

### Calling the API

```javascript
import { api } from './services/api';

// In your component
const fetchData = async () => {
  const data = await api.getDashboardStats(businessId);
  setStats(data);
};
```

## 📄 License

MIT License - Hackathon Project

---

**Built with ❤️ for real-time financial monitoring**
