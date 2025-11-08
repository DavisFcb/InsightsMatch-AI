import React, { useState, useEffect, useCallback } from 'react';
import Header from './components/Header';
import DashboardStats from './components/DashboardStats';
import CashFlowChart from './components/CashFlowChart';
import AlertList from './components/AlertList';
import TransactionList from './components/TransactionList';
import { useWebSocket } from './hooks/useWebSocket';
import { api } from './services/api';
import OpportunityCard from './components/OpportunityCard';
import Toast from './components/Toast';
import LoginPage from './pages/LoginPage';
import RMDashboard from './pages/RMDashboard';
import { RefreshCw } from 'lucide-react';

// Mock data - COMMENTED OUT - Now using backend API
// const MOCK_BUSINESSES = [
//   { business_id: 'BUS001', business_name: 'Tech Solutions Inc' },
//   { business_id: 'BUS002', business_name: 'Retail Ventures LLC' },
//   { business_id: 'BUS003', business_name: 'Food Services Co' },
// ];

// const MOCK_STATS = {
//   current_balance: '245678.50',
//   total_income: '589432.75',
//   total_expenses: '343754.25',
//   net_cash_flow: '245678.50',
//   active_alerts: '3',
//   transaction_count: '1247',
// };

// const MOCK_CASH_FLOW = [
//   { date: '2025-10-08', income: '12500', expenses: '8200', balance: '234500' },
//   { date: '2025-10-15', income: '15800', expenses: '9100', balance: '241200' },
//   { date: '2025-10-22', income: '18200', expenses: '11500', balance: '247900' },
//   { date: '2025-10-29', income: '14600', expenses: '8900', balance: '253600' },
//   { date: '2025-11-05', income: '16900', expenses: '10200', balance: '260300' },
//   { date: '2025-11-07', income: '13400', expenses: '7800', balance: '265900' },
// ];

// const MOCK_ALERTS = [
//   {
//     id: '1',
//     business_id: 'BUS001',
//     severity: 'high',
//     alert_type: 'LARGE_TRANSACTION',
//     message: 'Large outgoing transaction detected: $45,000 to Vendor XYZ',
//     transaction_id: 'TXN001',
//     is_read: 'false',
//     is_resolved: 'false',
//     created_at: new Date().toISOString(),
//   },
//   {
//     id: '2',
//     business_id: 'BUS001',
//     severity: 'medium',
//     alert_type: 'CASH_FLOW_DIP',
//     message: 'Cash flow decreased by 32% compared to last week',
//     is_read: 'false',
//     is_resolved: 'false',
//     created_at: new Date(Date.now() - 3600000).toISOString(),
//   },
//   {
//     id: '3',
//     business_id: 'BUS001',
//     severity: 'low',
//     alert_type: 'STATISTICAL_ANOMALY',
//     message: 'Unusual spending pattern detected in Office Supplies category',
//     is_read: 'true',
//     is_resolved: 'false',
//     created_at: new Date(Date.now() - 7200000).toISOString(),
//   },
// ];

// const MOCK_TRANSACTIONS = [
//   { id: '1', business_id: 'BUS001', amount: '12500.00', transaction_type: 'credit', category: 'Sales', description: 'Product sales - Q4', created_at: new Date().toISOString() },
//   { id: '2', business_id: 'BUS001', amount: '-3200.50', transaction_type: 'debit', category: 'Utilities', description: 'Monthly utilities bill', created_at: new Date(Date.now() - 1800000).toISOString() },
//   { id: '3', business_id: 'BUS001', amount: '8900.00', transaction_type: 'credit', category: 'Services', description: 'Consulting services rendered', created_at: new Date(Date.now() - 3600000).toISOString() },
//   { id: '4', business_id: 'BUS001', amount: '-1500.00', transaction_type: 'debit', category: 'Office Supplies', description: 'Office equipment purchase', created_at: new Date(Date.now() - 5400000).toISOString() },
//   { id: '5', business_id: 'BUS001', amount: '25000.00', transaction_type: 'credit', category: 'Sales', description: 'Major client payment received', created_at: new Date(Date.now() - 7200000).toISOString() },
// ];

function App() {
  const [selectedBusiness, setSelectedBusiness] = useState(null);
  const [businesses, setBusinesses] = useState([]);
  const [role, setRole] = useState(null); // null | 'BUSINESS' | 'RM'
  const [opportunities, setOpportunities] = useState([]);
  const [dashboardStats, setDashboardStats] = useState(null);
  const [cashFlowData, setCashFlowData] = useState([]);
  const [alerts, setAlerts] = useState([]);
  const [transactions, setTransactions] = useState([]);
  const [isLoading, setIsLoading] = useState(true);
  const [toast, setToast] = useState(null);

  const showToast = useCallback((type, message) => {
    setToast({ type, message });
  }, []);

  const hideToast = useCallback(() => {
    setToast(null);
  }, []);

  // WebSocket message handler
  const handleWebSocketMessage = useCallback((message) => {
    console.log('WebSocket message:', message);

    if (message.type === 'transaction') {
      // Add new transaction to the list
      setTransactions((prev) => [message.data, ...prev.slice(0, 49)]);
      
      // Refresh dashboard stats
      if (message.data.business_unit_id === selectedBusiness || message.data.business_id === selectedBusiness) {
        fetchDashboardStats();
      }
    } else if (message.type === 'alert') {
      // Add new alert to the list
      setAlerts((prev) => [message.data, ...prev]);
      
      // Refresh dashboard stats
      if (message.data.business_unit_id === selectedBusiness || message.data.business_id === selectedBusiness) {
        fetchDashboardStats();
      }
    }
  }, [selectedBusiness]);

  // Initialize WebSocket
  const { isConnected, connectionStatus } = useWebSocket(handleWebSocketMessage);

  // Fetch businesses from API
  const fetchBusinesses = async () => {
    try {
      const data = await api.getBusinesses();
      // backend returns { business_units: [...] }
      const units = data.business_units || []
      if (units.length > 0) {
        setBusinesses(units);
        if (!selectedBusiness) {
          setSelectedBusiness(units[0].unit_id);
        }
      }
    } catch (error) {
      console.error('Failed to fetch businesses:', error);
    }
  };

  // Fetch dashboard stats from API
  const fetchDashboardStats = async () => {
    if (!selectedBusiness) return;
    
    try {
      const data = await api.getDashboardStats(selectedBusiness);
      setDashboardStats(data);
    } catch (error) {
      console.error('Failed to fetch dashboard stats:', error);
    }
  };

  // Fetch cash flow data from API
  const fetchCashFlowData = async () => {
    if (!selectedBusiness) return;
    
    try {
      const data = await api.getCashFlowTrend(selectedBusiness, 30);
      console.log(data.data)
      setCashFlowData(data.data || []);
    } catch (error) {
      console.error('Failed to fetch cash flow data:', error);
    }
  };

  // Fetch alerts from API
  const fetchAlerts = async () => {
    if (!selectedBusiness) return;
    
    try {
      const data = await api.getAlerts({ 
        business_unit_id: selectedBusiness, 
        limit: 20 
      });
      setAlerts(data || []);
    } catch (error) {
      console.error('Failed to fetch alerts:', error);
    }
  };

  // Fetch transactions from API
  const fetchTransactions = async () => {
    if (!selectedBusiness) return;
    
    try {
      const data = await api.getTransactions({ 
        business_unit_id: selectedBusiness, 
        limit: 50 
      });
      setTransactions(data || []);
    } catch (error) {
      console.error('Failed to fetch transactions:', error);
    }
  };

  // Load all data
  const loadAllData = async () => {
    setIsLoading(true);
    try {
      await Promise.all([
        fetchDashboardStats(),
        fetchCashFlowData(),
        fetchAlerts(),
        fetchTransactions(),
        fetchOpportunityDeck(),
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const fetchOpportunityDeck = async () => {
    if (!selectedBusiness) return
    try {
      const deck = await api.getOpportunityDeck(selectedBusiness)
      setOpportunities(deck || [])
    } catch (err) {
      console.error('Failed to fetch opportunity deck', err)
      showToast('error', 'Failed to load opportunities')
    }
  }

  // Alert actions - now call API
  const handleMarkRead = async (alertId) => {
    try {
      await api.updateAlert(alertId, { is_read: true });
      setAlerts((prev) =>
        prev.map((alert) =>
          alert.id === alertId ? { ...alert, is_read: true } : alert
        )
      );
    } catch (error) {
      console.error('Failed to mark alert as read:', error);
    }
  };

  const handleResolveAlert = async (alertId) => {
    try {
      await api.updateAlert(alertId, { is_resolved: true });
      setAlerts((prev) =>
        prev.map((alert) =>
          alert.id === alertId ? { ...alert, is_resolved: true } : alert
        )
      );
      fetchDashboardStats(); // Refresh stats
    } catch (error) {
      console.error('Failed to resolve alert:', error);
    }
  };

  const handleDeleteAlert = async (alertId) => {
    try {
      await api.deleteAlert(alertId);
      setAlerts((prev) => prev.filter((alert) => alert.id !== alertId));
      fetchDashboardStats(); // Refresh stats
    } catch (error) {
      console.error('Failed to delete alert:', error);
    }
  };

  // Initial load - fetch businesses
  useEffect(() => {
    fetchBusinesses();
  }, []);

  // Load data when business changes
  useEffect(() => {
    if (selectedBusiness) {
      loadAllData();
    }
  }, [selectedBusiness]);

  // Login flow handler
  const handleLoginContinue = ({ role: selectedRole, unit }) => {
    setRole(selectedRole)
    if (selectedRole === 'RM') {
      setSelectedBusiness(null)
    } else {
      setSelectedBusiness(unit)
    }
  }

  // If not logged in, show login page
  if (!role) {
    return <LoginPage onContinue={handleLoginContinue} />
  }

  if (role === 'RM') {
    return <RMDashboard />
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <Header
        selectedBusiness={selectedBusiness}
        businesses={businesses}
        onBusinessChange={setSelectedBusiness}
        connectionStatus={connectionStatus}
      />

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Refresh Button */}
        <div className="flex justify-end mb-4">
          <button
            onClick={loadAllData}
            disabled={isLoading}
            className="flex items-center gap-2 px-4 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-colors"
          >
            <RefreshCw className={`w-4 h-4 ${isLoading ? 'animate-spin' : ''}`} />
            Refresh
          </button>
        </div>

        {/* Dashboard Stats */}
        <DashboardStats stats={dashboardStats} isLoading={isLoading} />

        {/* Cash Flow Chart */}
        <div className="mb-8">
          <CashFlowChart data={cashFlowData} isLoading={isLoading} />
        </div>

        {/* Alerts and Transactions Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
          <AlertList
            alerts={alerts}
            isLoading={isLoading}
            onMarkRead={handleMarkRead}
            onResolve={handleResolveAlert}
            onDelete={handleDeleteAlert}
          />
          
          <TransactionList
            transactions={transactions}
            isLoading={isLoading}
            title="Recent Transactions"
          />
        </div>

        {/* Opportunity Deck (Business view) */}
        <div className="mt-8">
          <h2 className="text-xl font-semibold mb-4">Opportunities</h2>
          {opportunities.length === 0 ? (
            <div className="bg-white rounded-lg shadow p-12 text-center">
              <div className="text-6xl mb-4">🎉</div>
              <h3 className="text-lg font-bold text-gray-900 mb-2">All Caught Up!</h3>
              <p className="text-sm text-gray-500">No new opportunities at this time. Check back soon!</p>
            </div>
          ) : (
            opportunities.map((opp) => (
              <OpportunityCard
                key={opp.id}
                opportunity={opp}
                onSwipe={async (id, action) => {
                  try {
                    await api.swipeOpportunity(id, {
                      opportunity_id: id,
                      business_unit_id: selectedBusiness,
                      action: action
                    })
                    
                    const actionMessages = {
                      interested: 'Opportunity marked as interested!',
                      not_now: 'Opportunity saved for later',
                      dismissed: 'Opportunity dismissed'
                    };
                    
                    showToast('success', actionMessages[action] || 'Swipe recorded');
                    
                    // remove from deck locally
                    setOpportunities((prev) => prev.filter((o) => o.id !== id))
                  } catch (err) {
                    console.error('Failed to swipe', err)
                    showToast('error', 'Failed to record your response. Please try again.')
                  }
                }}
              />
            ))
          )}
        </div>

        {/* Footer */}
        <footer className="mt-12 text-center text-sm text-gray-500">
          <p>Real-Time Financial Dashboard • AI-Powered Analytics & Alerts</p>
          <p className="mt-1">
            {isConnected ? (
              <span className="text-green-600">● Live streaming active</span>
            ) : (
              <span className="text-gray-400">○ Not connected</span>
            )}
          </p>
        </footer>
      </main>

      {toast && (
        <Toast
          type={toast.type}
          message={toast.message}
          onClose={hideToast}
        />
      )}
    </div>
  );
}

export default App;
