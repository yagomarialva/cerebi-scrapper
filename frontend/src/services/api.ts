import axios from 'axios';
import { Pokemon, PaginatedPokemonResponse, ScrapingTask, ApiStats, HealthCheck } from '../types/pokemon';

const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const api = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor
api.interceptors.request.use(
  (config) => {
    console.log(`Making API request: ${config.method?.toUpperCase()} ${config.url}`);
    return config;
  },
  (error) => {
    console.error('Request error:', error);
    return Promise.reject(error);
  }
);

// Response interceptor
api.interceptors.response.use(
  (response) => {
    return response;
  },
  (error) => {
    console.error('Response error:', error);
    if (error.response?.status === 404) {
      console.warn('Resource not found');
    } else if (error.response?.status >= 500) {
      console.error('Server error');
    }
    return Promise.reject(error);
  }
);

export const pokemonApi = {
  // Pokemon endpoints
  getAllPokemon: async (params?: {
    skip?: number;
    limit?: number;
    search?: string;
    type_filter?: string;
  }): Promise<PaginatedPokemonResponse> => {
    const response = await api.get('/api/v1/pokemon/', { params });
    return response.data;
  },

  getPokemonById: async (id: number): Promise<Pokemon> => {
    const response = await api.get(`/api/v1/pokemon/${id}`);
    return response.data;
  },

  getPokemonByDex: async (nationalDex: number): Promise<Pokemon> => {
    const response = await api.get(`/api/v1/pokemon/dex/${nationalDex}`);
    return response.data;
  },

  getPokemonByName: async (name: string): Promise<Pokemon> => {
    const response = await api.get(`/api/v1/pokemon/name/${name}`);
    return response.data;
  },

  deletePokemon: async (id: number): Promise<{ message: string }> => {
    const response = await api.delete(`/api/v1/pokemon/${id}`);
    return response.data;
  },

  // Scraping endpoints
  startScraping: async (params?: {
    pokemon_name?: string;
    national_dex?: number;
  }): Promise<ScrapingTask> => {
    const response = await api.post('/api/v1/pokemon/scrape', null, { params });
    return response.data;
  },

  getScrapingTasks: async (limit: number = 10): Promise<ScrapingTask[]> => {
    const response = await api.get('/api/v1/pokemon/scrape/tasks', {
      params: { limit }
    });
    return response.data;
  },

  getScrapingTask: async (taskId: number): Promise<ScrapingTask> => {
    const response = await api.get(`/api/v1/pokemon/scrape/tasks/${taskId}`);
    return response.data;
  },

  // System endpoints
  getApiInfo: async (): Promise<{
    message: string;
    version: string;
    docs: string;
    redoc: string;
  }> => {
    const response = await api.get('/');
    return response.data;
  },

  getHealthCheck: async (): Promise<HealthCheck> => {
    const response = await api.get('/health');
    return response.data;
  },

  getStats: async (): Promise<ApiStats> => {
    const response = await api.get('/stats');
    return response.data;
  },
};

export default api;