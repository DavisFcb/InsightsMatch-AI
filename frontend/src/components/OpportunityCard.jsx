import React, { useState } from 'react';
import { TrendingUp, DollarSign, Tag } from 'lucide-react';

export default function OpportunityCard({ opportunity, onSwipe }) {
  const [isLoading, setIsLoading] = useState(false);

  if (!opportunity) return null;

  const handleAction = async (action) => {
    setIsLoading(true);
    try {
      await onSwipe(opportunity.id, action);
    } catch (err) {
      console.error('Swipe failed', err);
    } finally {
      setIsLoading(false);
    }
  };

  const priorityColors = {
    low: 'bg-blue-100 text-blue-800',
    medium: 'bg-yellow-100 text-yellow-800',
    high: 'bg-orange-100 text-orange-800',
    critical: 'bg-red-100 text-red-800',
  };

  return (
    <div className="bg-white shadow-lg rounded-xl p-6 mb-4 border border-gray-200 hover:shadow-xl transition-shadow">
      {/* Header */}
      <div className="flex items-start justify-between mb-4">
        <div className="flex-1">
          <h3 className="text-xl font-bold text-gray-900 mb-2">{opportunity.title}</h3>
          <div className="flex items-center gap-2">
            <span className={`inline-flex items-center gap-1 px-2 py-1 rounded-full text-xs font-medium ${priorityColors[opportunity.priority]}`}>
              <Tag className="w-3 h-3" />
              {opportunity.priority.toUpperCase()}
            </span>
            {opportunity.potential_value && (
              <span className="inline-flex items-center gap-1 text-xs text-green-700 bg-green-50 px-2 py-1 rounded-full font-medium">
                <DollarSign className="w-3 h-3" />
                R{opportunity.potential_value.toLocaleString()} potential value
              </span>
            )}
          </div>
        </div>
        <TrendingUp className="w-8 h-8 text-blue-600" />
      </div>

      {/* Insight Summary */}
      <div className="bg-blue-50 border-l-4 border-blue-500 p-3 mb-4">
        <p className="text-sm font-medium text-blue-900">{opportunity.insight_summary}</p>
      </div>

      {/* Description */}
      <p className="text-sm text-gray-700 mb-4 leading-relaxed">{opportunity.description}</p>

      {/* Recommended Action */}
      {opportunity.recommended_action && (
        <div className="bg-gray-50 rounded-lg p-3 mb-4">
          <p className="text-xs font-semibold text-gray-500 uppercase mb-1">Recommended Action</p>
          <p className="text-sm text-gray-800">{opportunity.recommended_action}</p>
        </div>
      )}

      {/* Action Buttons */}
      <div className="flex gap-3">
        <button
          onClick={() => handleAction('interested')}
          disabled={isLoading}
          className="flex-1 px-4 py-3 bg-green-600 hover:bg-green-700 text-white font-semibold rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Processing...' : '✓ Interested'}
        </button>
        <button
          onClick={() => handleAction('not_now')}
          disabled={isLoading}
          className="flex-1 px-4 py-3 bg-yellow-500 hover:bg-yellow-600 text-white font-semibold rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Processing...' : '⏸ Not Now'}
        </button>
        <button
          onClick={() => handleAction('dismissed')}
          disabled={isLoading}
          className="flex-1 px-4 py-3 bg-gray-400 hover:bg-gray-500 text-white font-semibold rounded-lg transition-colors disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {isLoading ? 'Processing...' : '✕ Dismiss'}
        </button>
      </div>
    </div>
  );
}
