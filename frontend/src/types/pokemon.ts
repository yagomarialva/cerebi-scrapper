export interface Pokemon {
  id: number;
  national_dex: number;
  name: string;
  types: string[];
  abilities: Ability[];
  base_stats: BaseStats;
  evolution_details: EvolutionDetails;
  moves: Moves;
  breeding_info: BreedingInfo;
  alternate_forms: string[];
  url: string;
  created_at: string;
  updated_at?: string;
}

export interface Ability {
  name: string;
  hidden?: boolean;
  description?: string;
}

export interface BaseStats {
  hp: number;
  attack: number;
  defense: number;
  sp_attack: number;
  sp_defense: number;
  speed: number;
  total?: number;
}

export interface EvolutionDetails {
  pre_evolution?: string;
  evolution_method?: string;
  next_evolutions?: Evolution[];
}

export interface Evolution {
  name: string;
  method: string;
  level?: number;
  item?: string;
  condition?: string;
}

export interface Moves {
  level_up?: Move[];
  tm?: Move[];
  egg?: Move[];
  tutor?: Move[];
}

export interface Move {
  name: string;
  level?: number;
  type?: string;
  category?: string;
  power?: number;
  accuracy?: number;
  pp?: number;
  description?: string;
}

export interface BreedingInfo {
  egg_groups: string[];
  hatch_cycles: number;
  gender_ratio: {
    male: number;
    female: number;
  };
}

export interface ScrapingTask {
  id: number;
  pokemon_name?: string;
  status: 'pending' | 'running' | 'completed' | 'failed';
  started_at: string;
  completed_at?: string;
  error_message?: string;
}

export interface PaginatedPokemonResponse {
  items: Pokemon[];
  total: number;
  page: number;
  size: number;
  pages: number;
}

export interface ApiStats {
  total_pokemon: number;
  recent_scraping_tasks: number;
  api_version: string;
}

export interface HealthCheck {
  status: 'healthy' | 'unhealthy';
  database: 'connected' | 'disconnected';
  error?: string;
  timestamp: string;
}