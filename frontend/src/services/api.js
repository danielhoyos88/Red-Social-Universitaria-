import axios from 'axios';

const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Interceptor para agregar token a las peticiones
api.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// TODO: Persona 5 - Implementar servicios de autenticación
export const authService = {
  register: (userData) => api.post('/auth/register', userData),
  login: (credentials) => api.post('/auth/login', credentials),
  logout: () => localStorage.removeItem('token'),
};

// TODO: Persona 5 - Implementar servicios de usuario
export const userService = {
  getProfile: (userId) => api.get(`/users/profile/${userId}`),
  updateProfile: (profileData) => api.put('/users/profile', profileData),
};

// TODO: Persona 6 - Implementar servicios de matching
export const matchingService = {
  getSuggestions: () => api.get('/matching/suggestions'),
  likeUser: (userId) => api.post(`/interactions/like/${userId}`),
  passUser: (userId) => api.post(`/interactions/pass/${userId}`),
  getMatches: () => api.get('/interactions/matches'),
};

// TODO: Persona 6 - Implementar servicios de mensajería
export const messageService = {
  getMessages: (matchId) => api.get(`/messages/${matchId}`),
  sendMessage: (messageData) => api.post('/messages/send', messageData),
};

export default api;
