import React from 'react';
import { X, CheckCircle, AlertTriangle, Clock } from 'lucide-react';
import { getSeverityColor, getSeverityIcon, formatDateTime, truncateText } from '../utils/formatters';

const AlertCard = ({ alert, onMarkRead, onResolve, onDelete }) => {
  // Convert to boolean - API returns actual booleans
  const isRead = alert.is_read === true || alert.is_read === 'true';
  const isResolved = alert.is_resolved === true || alert.is_resolved === 'true';
  
  const handleMarkRead = () => {
    if (onMarkRead && !isRead) {
      onMarkRead(alert.id);
    }
  };

  const handleResolve = () => {
    if (onResolve && !isResolved) {
      onResolve(alert.id);
    }
  };

  const handleDelete = () => {
    if (onDelete) {
      onDelete(alert.id);
    }
  };

  return (
    <div 
      className={`border rounded-lg p-4 mb-3 ${getSeverityColor(alert.severity)} ${!isRead ? 'border-l-4' : ''} animate-slide-in`}
      onClick={handleMarkRead}
    >
      <div className="flex items-start justify-between gap-3">
        <div className="flex-1">
          <div className="flex items-center gap-2 mb-2">
            <span className="text-lg">{getSeverityIcon(alert.severity)}</span>
            <h4 className="font-semibold text-sm">{alert.title || alert.alert_type}</h4>
            <span className={`text-xs px-2 py-0.5 rounded-full ${getSeverityColor(alert.severity)}`}>
              {alert.severity.toUpperCase()}
            </span>
            {!isRead && (
              <span className="w-2 h-2 bg-blue-600 rounded-full animate-pulse-ring"></span>
            )}
          </div>
          
          <p className="text-sm text-gray-700 mb-2">
            {truncateText(alert.description, 150)}
          </p>
          
          {alert.recommended_action && (
            <div className="bg-white bg-opacity-50 rounded p-2 mb-2">
              <p className="text-xs font-medium text-gray-600 mb-1">💡 Recommended Action:</p>
              <p className="text-xs text-gray-700">{truncateText(alert.recommended_action, 120)}</p>
            </div>
          )}
          
          <div className="flex items-center gap-4 text-xs text-gray-600">
            <div className="flex items-center gap-1">
              <Clock className="w-3 h-3" />
              {formatDateTime(alert.detected_at)}
            </div>
          </div>
        </div>
        
        <div className="flex flex-col gap-2">
          {!isResolved && (
            <button
              onClick={(e) => {
                e.stopPropagation();
                handleResolve();
              }}
              className="p-1 hover:bg-white rounded transition-colors"
              title="Mark as resolved"
            >
              <CheckCircle className="w-4 h-4 text-green-600" />
            </button>
          )}
          <button
            onClick={(e) => {
              e.stopPropagation();
              handleDelete();
            }}
            className="p-1 hover:bg-white rounded transition-colors"
            title="Delete"
          >
            <X className="w-4 h-4 text-gray-500" />
          </button>
        </div>
      </div>
      
      {isResolved && (
        <div className="mt-2 text-xs text-green-600 font-medium">
          ✓ Resolved
        </div>
      )}
    </div>
  );
};

const AlertList = ({ alerts, isLoading, onMarkRead, onResolve, onDelete }) => {
  if (isLoading) {
    return (
      <div className="bg-white border rounded-lg p-6 shadow-sm">
        <h3 className="text-lg font-semibold mb-4">Recent Alerts</h3>
        <div className="space-y-3">
          {[...Array(3)].map((_, i) => (
            <div key={i} className="border rounded-lg p-4 animate-pulse">
              <div className="h-4 bg-gray-200 rounded w-3/4 mb-2"></div>
              <div className="h-3 bg-gray-200 rounded w-full mb-2"></div>
              <div className="h-3 bg-gray-200 rounded w-2/3"></div>
            </div>
          ))}
        </div>
      </div>
    );
  }

  if (!alerts || alerts.length === 0) {
    return (
      <div className="bg-white border rounded-lg p-6 shadow-sm">
        <h3 className="text-lg font-semibold mb-4">Recent Alerts</h3>
        <div className="text-center py-8 text-gray-400">
          <AlertTriangle className="w-12 h-12 mx-auto mb-2 opacity-50" />
          <p>No alerts at the moment</p>
        </div>
      </div>
    );
  }

  const unreadCount = alerts.filter(a => a.is_read === false || a.is_read === 'false').length;

  return (
    <div className="bg-white border rounded-lg p-6 shadow-sm">
      <div className="flex items-center justify-between mb-4">
        <h3 className="text-lg font-semibold">Recent Alerts</h3>
        {unreadCount > 0 && (
          <span className="bg-red-100 text-red-800 text-xs font-medium px-2.5 py-0.5 rounded-full">
            {unreadCount} unread
          </span>
        )}
      </div>
      
      <div className="max-h-96 overflow-y-auto">
        {alerts.map((alert) => (
          <AlertCard
            key={alert.id}
            alert={alert}
            onMarkRead={onMarkRead}
            onResolve={onResolve}
            onDelete={onDelete}
          />
        ))}
      </div>
    </div>
  );
};

export default AlertList;
