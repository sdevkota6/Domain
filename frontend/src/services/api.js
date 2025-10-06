import axios from 'axios';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

// Create axios instance with default config
const apiClient = axios.create({
  baseURL: API,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add request interceptor to include auth token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('access_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// Add response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Clear token and redirect to login
      localStorage.removeItem('access_token');
      localStorage.removeItem('user');
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

// Domain API functions
export const domainApi = {
  // Get paginated domains with optional filtering
  getDomains: async (params = {}) => {
    const response = await apiClient.get('/domains/', { params });
    return response.data;
  },

  // Get featured domain for homepage
  getFeaturedDomain: async () => {
    const response = await apiClient.get('/domains/featured');
    return response.data;
  },

  // Get domain by ID
  getDomainById: async (domainId) => {
    const response = await apiClient.get(`/domains/${domainId}`);
    return response.data;
  },

  // Analyze a new domain
  analyzeDomain: async (domain) => {
    const response = await apiClient.post('/domains/analyze', { domain });
    return response.data;
  },

  // Get platform statistics
  getStats: async () => {
    const response = await apiClient.get('/domains/stats/overview');
    return response.data;
  },
};

// Authentication API functions
export const authApi = {
  // Register new user
  register: async (userData) => {
    const response = await apiClient.post('/auth/register', userData);
    return response.data;
  },

  // Login user
  login: async (credentials) => {
    const response = await apiClient.post('/auth/login', credentials);
    const { user, access_token } = response.data;
    
    // Store token and user data
    localStorage.setItem('access_token', access_token);
    localStorage.setItem('user', JSON.stringify(user));
    
    return response.data;
  },

  // Get current user profile
  getProfile: async () => {
    const response = await apiClient.get('/auth/me');
    return response.data;
  },

  // Logout user
  logout: async () => {
    localStorage.removeItem('access_token');
    localStorage.removeItem('user');
    await apiClient.post('/auth/logout');
  },
};

// Alert API functions
export const alertApi = {
  // Get user alerts
  getAlerts: async () => {
    const response = await apiClient.get('/alerts/');
    return response.data;
  },

  // Create new alert
  createAlert: async (alertData) => {
    const response = await apiClient.post('/alerts/', alertData);
    return response.data;
  },

  // Update alert
  updateAlert: async (alertId, updateData) => {
    const response = await apiClient.put(`/alerts/${alertId}`, updateData);
    return response.data;
  },

  // Delete alert
  deleteAlert: async (alertId) => {
    const response = await apiClient.delete(`/alerts/${alertId}`);
    return response.data;
  },
};

// Health check
export const healthCheck = async () => {
  const response = await apiClient.get('/health');
  return response.data;
};

export default apiClient;