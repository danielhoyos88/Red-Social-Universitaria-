// Configuración de la aplicación

export const API_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';
export const WS_URL = process.env.REACT_APP_WS_URL || 'ws://localhost:8000/api/messages/ws';

export const APP_CONFIG = {
  name: 'Red Social Universitaria',
  version: '1.0.0',
  tokenKey: 'auth_token',
  userKey: 'user_data',
};

export default APP_CONFIG;
