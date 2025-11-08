import React from 'react';
import { Activity, Wifi, WifiOff } from 'lucide-react';

const Header = ({ selectedBusiness, businesses, onBusinessChange, connectionStatus }) => {
  const getStatusColor = () => {
    switch (connectionStatus) {
      case 'connected':
        return 'text-green-600';
      case 'connecting':
        return 'text-yellow-600';
      case 'error':
        return 'text-red-600';
      default:
        return 'text-gray-400';
    }
  };

  const getStatusText = () => {
    switch (connectionStatus) {
      case 'connected':
        return 'Live';
      case 'connecting':
        return 'Connecting...';
      case 'error':
        return 'Error';
      default:
        return 'Disconnected';
    }
  };

  return (
    <header className="bg-white border-b shadow-sm">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-4">
        <div className="flex items-center justify-between">
          <div className="flex items-center gap-3">
            <div className="bg-blue-600 p-2 rounded-lg">
              <Activity className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Financial Dashboard</h1>
              <p className="text-sm text-gray-500">Real-time analytics & alerts</p>
            </div>
          </div>

          <div className="flex items-center gap-4">
            {/* Business Selector */}
            {businesses && businesses.length > 0 && (
              <select
                value={selectedBusiness}
                onChange={(e) => onBusinessChange(e.target.value)}
                className="px-4 py-2 border border-gray-300 rounded-lg focus:outline-none focus:ring-2 focus:ring-blue-500"
              >
                {businesses.map((business) => (
                  <option key={business.unit_id} value={business.unit_id}>
                    {business.name}
                  </option>
                ))}
              </select>
            )}

            {/* Connection Status */}
            <div className={`flex items-center gap-2 px-3 py-2 rounded-lg border ${
              connectionStatus === 'connected' ? 'border-green-200 bg-green-50' : 'border-gray-200 bg-gray-50'
            }`}>
              {connectionStatus === 'connected' ? (
                <Wifi className={`w-4 h-4 ${getStatusColor()}`} />
              ) : (
                <WifiOff className={`w-4 h-4 ${getStatusColor()}`} />
              )}
              <span className={`text-sm font-medium ${getStatusColor()}`}>
                {getStatusText()}
              </span>
              {connectionStatus === 'connected' && (
                <span className="w-2 h-2 bg-green-600 rounded-full animate-pulse"></span>
              )}
            </div>
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;
