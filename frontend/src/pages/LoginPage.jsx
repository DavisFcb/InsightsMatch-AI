import React, { useState } from 'react';
import { Building2, UserCog } from 'lucide-react';

export default function LoginPage({ onContinue }) {
  const [role, setRole] = useState('BUSINESS');
  const [unit, setUnit] = useState('HQ');

  const handleSubmit = (e) => {
    e.preventDefault();
    if (onContinue) {
      if (role === 'RM') onContinue({ role: 'RM' });
      else onContinue({ role: 'BUSINESS', unit });
    }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-gradient-to-br from-blue-50 to-indigo-100">
      <form onSubmit={handleSubmit} className="bg-white p-8 rounded-xl shadow-2xl w-full max-w-md">
        <div className="text-center mb-6">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Welcome</h1>
          <p className="text-sm text-gray-600">Financial Dashboard & Opportunity Matching</p>
        </div>

        <div className="mb-6">
          <label className="block mb-3 text-sm font-semibold text-gray-700">Select Your Role</label>
          <div className="grid grid-cols-2 gap-3">
            <button
              type="button"
              onClick={() => setRole('BUSINESS')}
              className={`flex items-center justify-center gap-2 p-4 rounded-lg border-2 transition-all ${
                role === 'BUSINESS'
                  ? 'border-blue-600 bg-blue-50 text-blue-700'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-gray-300'
              }`}
            >
              <Building2 className="w-5 h-5" />
              <span className="font-medium">Business</span>
            </button>
            <button
              type="button"
              onClick={() => setRole('RM')}
              className={`flex items-center justify-center gap-2 p-4 rounded-lg border-2 transition-all ${
                role === 'RM'
                  ? 'border-blue-600 bg-blue-50 text-blue-700'
                  : 'border-gray-200 bg-white text-gray-600 hover:border-gray-300'
              }`}
            >
              <UserCog className="w-5 h-5" />
              <span className="font-medium">RM</span>
            </button>
          </div>
        </div>

        {role === 'BUSINESS' && (
          <div className="mb-6">
            <label className="block mb-2 text-sm font-semibold text-gray-700">Business Unit</label>
            <select
              value={unit}
              onChange={(e) => setUnit(e.target.value)}
              className="w-full p-3 border-2 border-gray-200 rounded-lg focus:border-blue-500 focus:outline-none transition-colors"
            >
              <option value="HQ">🏢 HQ - Head Office</option>
              <option value="JHB">🏪 JHB - Johannesburg Branch</option>
            </select>
          </div>
        )}

        <button
          type="submit"
          className="w-full px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded-lg transition-colors shadow-md hover:shadow-lg"
        >
          Continue to Dashboard
        </button>
      </form>
    </div>
  );
}
