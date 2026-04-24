import axios from 'axios';

const api = axios.create({
  baseURL: '/api',  // nginx proxies to backend:8000/api
});

export default api;
