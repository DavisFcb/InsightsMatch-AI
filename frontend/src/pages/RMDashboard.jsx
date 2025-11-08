import React, { useEffect, useState } from 'react';
import { api } from '../services/api';
import { TrendingUp, Users, Activity, Heart, Clock, XCircle } from 'lucide-react';

export default function RMDashboard() {
  const [stats, setStats] = useState(null);
  const [engagement, setEngagement] = useState([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const load = async () => {
      setLoading(true);
      try {
        const [statsData, engagementData] = await Promise.all([
          api.getRMStats(),
          api.request('/api/v1/rm/business-units/engagement'),
        ]);
        setStats(statsData);
        setEngagement(engagementData.business_engagement || []);
      } catch (err) {
        console.error('Failed to load RM dashboard', err);
      } finally {
        setLoading(false);
      }
    };
    load();
  }, []);

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-blue-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading RM Dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <div className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-6 py-6">
          <div className="flex items-center gap-3">
            <div className="bg-blue-600 p-3 rounded-lg">
              <Users className="w-6 h-6 text-white" />
            </div>
            <div>
              <h1 className="text-2xl font-bold text-gray-900">Relationship Manager Dashboard</h1>
              <p className="text-sm text-gray-500">Monitor client engagement & revenue opportunities</p>
            </div>
          </div>
        </div>
      </div>

      <div className="max-w-7xl mx-auto px-6 py-8">
        {/* Summary Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <div className="bg-white p-6 rounded-lg shadow">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm text-gray-600">Total Opportunities</span>
              <TrendingUp className="w-5 h-5 text-blue-600" />
            </div>
            <p className="text-3xl font-bold text-gray-900">{stats?.total_opportunities || 0}</p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm text-gray-600">Total Engagement</span>
              <Activity className="w-5 h-5 text-green-600" />
            </div>
            <p className="text-3xl font-bold text-gray-900">
              {engagement.reduce((sum, b) => sum + (b.total_swipes || 0), 0)}
            </p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm text-gray-600">Interested</span>
              <Heart className="w-5 h-5 text-red-600" />
            </div>
            <p className="text-3xl font-bold text-gray-900">
              {engagement.reduce((sum, b) => sum + (b.interested || 0), 0)}
            </p>
          </div>

          <div className="bg-white p-6 rounded-lg shadow">
            <div className="flex items-center justify-between mb-2">
              <span className="text-sm text-gray-600">Active Businesses</span>
              <Users className="w-5 h-5 text-purple-600" />
            </div>
            <p className="text-3xl font-bold text-gray-900">{engagement.length}</p>
          </div>
        </div>

        {/* Business Engagement */}
        <section className="mb-8">
          <h2 className="text-xl font-bold text-gray-900 mb-4">Business Unit Engagement</h2>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            {engagement.map((business) => (
              <div key={business.business_unit_id} className="bg-white p-6 rounded-lg shadow">
                <h3 className="text-lg font-bold text-gray-900 mb-4">{business.business_unit_id}</h3>
                <div className="space-y-3">
                  <div className="flex items-center justify-between">
                    <span className="flex items-center gap-2 text-sm text-gray-600">
                      <Heart className="w-4 h-4 text-green-600" />
                      Interested
                    </span>
                    <span className="font-semibold text-gray-900">{business.interested || 0}</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="flex items-center gap-2 text-sm text-gray-600">
                      <Clock className="w-4 h-4 text-yellow-600" />
                      Not Now
                    </span>
                    <span className="font-semibold text-gray-900">{business.not_now || 0}</span>
                  </div>
                  <div className="flex items-center justify-between">
                    <span className="flex items-center gap-2 text-sm text-gray-600">
                      <XCircle className="w-4 h-4 text-gray-600" />
                      Dismissed
                    </span>
                    <span className="font-semibold text-gray-900">{business.dismissed || 0}</span>
                  </div>
                  <div className="pt-3 border-t">
                    <div className="flex items-center justify-between">
                      <span className="text-sm font-medium text-gray-900">Total Swipes</span>
                      <span className="text-lg font-bold text-blue-600">{business.total_swipes || 0}</span>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </section>

        {/* Opportunity Performance */}
        <section>
          <h2 className="text-xl font-bold text-gray-900 mb-4">Opportunity Performance</h2>
          <div className="bg-white rounded-lg shadow overflow-hidden">
            <table className="min-w-full divide-y divide-gray-200">
              <thead className="bg-gray-50">
                <tr>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Opportunity</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Type</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Priority</th>
                  <th className="px-6 py-3 text-left text-xs font-medium text-gray-500 uppercase">Business Units</th>
                  <th className="px-6 py-3 text-center text-xs font-medium text-gray-500 uppercase">Interested</th>
                  <th className="px-6 py-3 text-center text-xs font-medium text-gray-500 uppercase">Not Now</th>
                  <th className="px-6 py-3 text-center text-xs font-medium text-gray-500 uppercase">Dismissed</th>
                  <th className="px-6 py-3 text-center text-xs font-medium text-gray-500 uppercase">Engagement %</th>
                </tr>
              </thead>
              <tbody className="bg-white divide-y divide-gray-200">
                {stats?.opportunity_stats?.map((opp) => (
                  <tr key={opp.opportunity_id} className="hover:bg-gray-50">
                    <td className="px-6 py-4 text-sm font-medium text-gray-900">{opp.title}</td>
                    <td className="px-6 py-4 text-sm text-gray-600">{opp.opportunity_type}</td>
                    <td className="px-6 py-4">
                      <span className={`inline-flex px-2 py-1 text-xs font-semibold rounded-full ${
                        opp.priority === 'critical' ? 'bg-red-100 text-red-800' :
                        opp.priority === 'high' ? 'bg-orange-100 text-orange-800' :
                        opp.priority === 'medium' ? 'bg-yellow-100 text-yellow-800' :
                        'bg-blue-100 text-blue-800'
                      }`}>
                        {opp.priority}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-sm text-gray-600">
                      {opp.engaged_business_units && opp.engaged_business_units.length > 0 ? (
                        <div className="flex gap-1">
                          {opp.engaged_business_units.map(unit => (
                            <span key={unit} className="inline-flex px-2 py-1 text-xs font-medium bg-blue-50 text-blue-700 rounded">
                              {unit}
                            </span>
                          ))}
                        </div>
                      ) : (
                        <span className="text-gray-400 italic">No engagement</span>
                      )}
                    </td>
                    <td className="px-6 py-4 text-sm text-center text-green-600 font-semibold">{opp.interested_count}</td>
                    <td className="px-6 py-4 text-sm text-center text-yellow-600 font-semibold">{opp.not_now_count}</td>
                    <td className="px-6 py-4 text-sm text-center text-gray-600 font-semibold">{opp.dismissed_count}</td>
                    <td className="px-6 py-4 text-sm text-center font-bold text-blue-600">
                      {opp.engagement_rate ? `${opp.engagement_rate.toFixed(1)}%` : '0%'}
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        </section>
      </div>
    </div>
  );
}
