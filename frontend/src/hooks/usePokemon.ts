import { useQuery, useMutation, useQueryClient } from 'react-query';
import { pokemonApi } from '../services/api';
import { Pokemon, PaginatedPokemonResponse, ScrapingTask } from '../types/pokemon';

// Pokemon queries
export const usePokemonList = (params?: {
  skip?: number;
  limit?: number;
  search?: string;
  type_filter?: string;
}) => {
  return useQuery<PaginatedPokemonResponse, Error>(
    ['pokemon', 'list', params],
    () => pokemonApi.getAllPokemon(params),
    {
      keepPreviousData: true,
      staleTime: 5 * 60 * 1000, // 5 minutes
      cacheTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

export const usePokemon = (id: number) => {
  return useQuery<Pokemon, Error>(
    ['pokemon', 'detail', id],
    () => pokemonApi.getPokemonById(id),
    {
      enabled: !!id,
      staleTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

export const usePokemonByName = (name: string) => {
  return useQuery<Pokemon, Error>(
    ['pokemon', 'name', name],
    () => pokemonApi.getPokemonByName(name),
    {
      enabled: !!name,
      staleTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

export const usePokemonByDex = (nationalDex: number) => {
  return useQuery<Pokemon, Error>(
    ['pokemon', 'dex', nationalDex],
    () => pokemonApi.getPokemonByDex(nationalDex),
    {
      enabled: !!nationalDex,
      staleTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

// Scraping mutations and queries
export const useStartScraping = () => {
  const queryClient = useQueryClient();
  
  return useMutation(
    (params?: { pokemon_name?: string; national_dex?: number }) =>
      pokemonApi.startScraping(params),
    {
      onSuccess: () => {
        // Invalidate scraping tasks to refetch the list
        queryClient.invalidateQueries(['scraping', 'tasks']);
      },
    }
  );
};

export const useScrapingTasks = (limit: number = 10) => {
  return useQuery<ScrapingTask[], Error>(
    ['scraping', 'tasks', limit],
    () => pokemonApi.getScrapingTasks(limit),
    {
      refetchInterval: 5000, // Refetch every 5 seconds for real-time updates
      staleTime: 0, // Always consider stale for real-time updates
    }
  );
};

export const useScrapingTask = (taskId: number) => {
  return useQuery<ScrapingTask, Error>(
    ['scraping', 'task', taskId],
    () => pokemonApi.getScrapingTask(taskId),
    {
      enabled: !!taskId,
      refetchInterval: (data) => {
        // Stop refetching if task is completed or failed
        return data?.status === 'running' || data?.status === 'pending' ? 3000 : false;
      },
    }
  );
};

export const useDeletePokemon = () => {
  const queryClient = useQueryClient();
  
  return useMutation(
    (id: number) => pokemonApi.deletePokemon(id),
    {
      onSuccess: () => {
        // Invalidate pokemon list to refetch
        queryClient.invalidateQueries(['pokemon', 'list']);
      },
    }
  );
};

// System queries
export const useApiStats = () => {
  return useQuery(
    ['api', 'stats'],
    () => pokemonApi.getStats(),
    {
      refetchInterval: 30000, // Refetch every 30 seconds
      staleTime: 10000, // 10 seconds
    }
  );
};

export const useHealthCheck = () => {
  return useQuery(
    ['api', 'health'],
    () => pokemonApi.getHealthCheck(),
    {
      refetchInterval: 30000, // Refetch every 30 seconds
      staleTime: 10000, // 10 seconds
      retry: 1, // Only retry once for health checks
    }
  );
};