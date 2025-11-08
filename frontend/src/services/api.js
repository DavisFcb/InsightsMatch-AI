// API Configuration
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000';
const WS_URL = import.meta.env.VITE_WS_URL || 'ws://127.0.0.1:8000/ws';

// API Service
class ApiService {
  constructor(baseURL) {
    this.baseURL = baseURL;
  }

  async request(endpoint, options = {}) {
    const url = `${this.baseURL}${endpoint}`;
    
    try {
      const response = await fetch(url, {
        ...options,
        headers: {
          'Content-Type': 'application/json',
          ...options.headers,
        },
      });

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`);
      }

      return await response.json();
    } catch (error) {
      console.error('API request failed:', error);
      throw error;
    }
  }

  // Health check
  async getHealth() {
    return this.request('/health');
  }

  // Businesses
  async getBusinesses() {
    // backend route returns { business_units: [...] }
    return this.request('/api/v1/business-units');
  }

  // Opportunities
  async getOpportunityDeck(businessUnitId) {
    return this.request(`/api/v1/opportunities/${businessUnitId}/deck`);
  }

  async swipeOpportunity(opportunityId, data) {
    return this.request(`/api/v1/opportunities/${opportunityId}/swipe`, {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  async getAllOpportunities() {
    return this.request('/api/v1/opportunities');
  }

  async getRMStats() {
    return this.request('/api/v1/rm/opportunities/stats');
  }

  // Dashboard
  async getDashboardStats(businessId) {
    return this.request(`/api/v1/analytics/dashboard/${businessId}`);
  }

  // Transactions
  async getTransactions(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return this.request(`/api/v1/transactions?${queryString}`);
  }

  async getTransaction(id) {
    return this.request(`/api/v1/transactions/${id}`);
  }

  async createTransaction(data) {
    return this.request('/api/v1/transactions', {
      method: 'POST',
      body: JSON.stringify(data),
    });
  }

  // Alerts
  async getAlerts(params = {}) {
    const queryString = new URLSearchParams(params).toString();
    return this.request(`/api/v1/alerts?${queryString}`);
  }

  async getAlert(id) {
    return this.request(`/api/v1/alerts/${id}`);
  }

  async updateAlert(id, data) {
    return this.request(`/api/v1/alerts/${id}`, {
      method: 'PATCH',
      body: JSON.stringify(data),
    });
  }

  async deleteAlert(id) {
    return this.request(`/api/v1/alerts/${id}`, {
      method: 'DELETE',
    });
  }

  // Analytics
  async getCashFlowTrend(businessId, days = 30) {
    return this.request(`/api/v1/analytics/cash-flow/${businessId}?days=${days}`);
  }

  async getCategoryBreakdown(businessId, transactionType = 'expense', days = 30) {
    return this.request(
      `/api/v1/analytics/category-breakdown/${businessId}?transaction_type=${transactionType}&days=${days}`
    );
  }

  async getRecentAlerts(businessId, limit = 10) {
    return this.request(`/api/v1/analytics/recent-alerts/${businessId}?limit=${limit}`);
  }
}

// Export singleton instance
const api = new ApiService(API_BASE_URL);
export { api, WS_URL, API_BASE_URL };
