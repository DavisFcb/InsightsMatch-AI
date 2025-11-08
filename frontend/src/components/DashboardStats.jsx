import React from 'react';
import { TrendingUp, TrendingDown, DollarSign, AlertTriangle, Activity } from 'lucide-react';
import { formatCurrency } from '../utils/formatters';

const StatCard = ({ title, value, change, icon: Icon, trend, type = 'default' }) => {
  const getCardStyle = () => {
    switch (type) {
      case 'success':
        return 'border-green-200 bg-green-50';
      case 'danger':
        return 'border-red-200 bg-red-50';
      case 'warning':
        return 'border-yellow-200 bg-yellow-50';
      default:
        return 'border-gray-200 bg-white';
    }
  };

  const getTrendIcon = () => {
    if (trend === 'up') return <TrendingUp className="w-4 h-4 text-green-600" />;
    if (trend === 'down') return <TrendingDown className="w-4 h-4 text-red-600" />;
    return null;
  };

  return (
    <div className={`border rounded-lg p-6 ${getCardStyle()} shadow-sm hover:shadow-md transition-shadow`}>
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-sm font-medium text-gray-600">{title}</h3>
        {Icon && <Icon className="w-5 h-5 text-gray-400" />}
      </div>
      <div className="flex items-baseline justify-between">
        <p className="text-2xl font-bold text-gray-900">{value}</p>
        {change !== undefined && (
          <div className="flex items-center gap-1 text-sm">
            {getTrendIcon()}
            <span className={trend === 'up' ? 'text-green-600' : 'text-red-600'}>
              {change}
            </span>
          </div>
        )}
      </div>
    </div>
  );
};

const DashboardStats = ({ stats, isLoading }) => {
  if (isLoading) {
    return (
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
        {[...Array(4)].map((_, i) => (
          <div key={i} className="border rounded-lg p-6 bg-white animate-pulse">
            <div className="h-4 bg-gray-200 rounded w-1/2 mb-4"></div>
            <div className="h-8 bg-gray-200 rounded w-3/4"></div>
          </div>
        ))}
      </div>
    );
  }

  if (!stats) return null;

  // Parse values - API returns numbers, but convert to ensure
  const currentBalance = parseFloat(stats.current_balance || 0);
  const todayIncome = parseFloat(stats.today_income || 0);
  const todayExpenses = parseFloat(stats.today_expenses || 0);
  const weekIncome = parseFloat(stats.week_income || 0);
  const unreadAlerts = parseInt(stats.unread_alerts || 0, 10);
  
  const todayNetFlow = todayIncome - todayExpenses;

  return (
    <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
      <StatCard
        title="Current Balance"
        value={formatCurrency(currentBalance)}
        icon={DollarSign}
        type="default"
      />
      
      <StatCard
        title="Today's Net Flow"
        value={formatCurrency(todayNetFlow)}
        trend={todayNetFlow >= 0 ? 'up' : 'down'}
        icon={Activity}
        type={todayNetFlow >= 0 ? 'success' : 'danger'}
      />
      
      <StatCard
        title="Unread Alerts"
        value={unreadAlerts.toString()}
        icon={AlertTriangle}
        type={unreadAlerts > 0 ? 'warning' : 'default'}
      />
      
      <StatCard
        title="Week's Income"
        value={formatCurrency(weekIncome)}
        icon={TrendingUp}
        type="success"
      />
    </div>
  );
};

export default DashboardStats;
