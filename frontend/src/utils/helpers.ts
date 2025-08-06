import { BaseStats } from '../types/pokemon';

// Type color mapping
export const getTypeColor = (type: string): string => {
  const colors: Record<string, string> = {
    normal: '#A8A878',
    fire: '#F08030',
    water: '#6890F0',
    electric: '#F8D030',
    grass: '#78C850',
    ice: '#98D8D8',
    fighting: '#C03028',
    poison: '#A040A0',
    ground: '#E0C068',
    flying: '#A890F0',
    psychic: '#F85888',
    bug: '#A8B820',
    rock: '#B8A038',
    ghost: '#705898',
    dragon: '#7038F8',
    dark: '#705848',
    steel: '#B8B8D0',
    fairy: '#EE99AC',
  };
  return colors[type.toLowerCase()] || '#68A090';
};

// Format Pokemon name
export const formatPokemonName = (name: string): string => {
  return name
    .split('-')
    .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(' ');
};

// Format National Dex number with leading zeros
export const formatDexNumber = (dexNumber: number): string => {
  return `#${String(dexNumber).padStart(3, '0')}`;
};

// Calculate total base stats
export const calculateTotalStats = (stats: BaseStats): number => {
  return stats.hp + stats.attack + stats.defense + stats.sp_attack + stats.sp_defense + stats.speed;
};

// Get stat color based on value
export const getStatColor = (statValue: number, statName: string): string => {
  const maxStats: Record<string, number> = {
    hp: 255,
    attack: 190,
    defense: 230,
    sp_attack: 194,
    sp_defense: 230,
    speed: 180,
  };

  const max = maxStats[statName.toLowerCase()] || 200;
  const percentage = (statValue / max) * 100;

  if (percentage >= 80) return '#10B981'; // Green
  if (percentage >= 60) return '#F59E0B'; // Yellow
  if (percentage >= 40) return '#F97316'; // Orange
  return '#EF4444'; // Red
};

// Format date for display
export const formatDate = (dateString: string): string => {
  const date = new Date(dateString);
  return date.toLocaleDateString('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
};

// Get status color for scraping tasks
export const getStatusColor = (status: string): string => {
  const colors: Record<string, string> = {
    pending: '#F59E0B',
    running: '#3B82F6',
    completed: '#10B981',
    failed: '#EF4444',
  };
  return colors[status] || '#6B7280';
};

// Format time ago
export const timeAgo = (dateString: string): string => {
  const now = new Date();
  const date = new Date(dateString);
  const diffInSeconds = Math.floor((now.getTime() - date.getTime()) / 1000);

  if (diffInSeconds < 60) return 'just now';
  if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)}m ago`;
  if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)}h ago`;
  if (diffInSeconds < 2592000) return `${Math.floor(diffInSeconds / 86400)}d ago`;
  return date.toLocaleDateString();
};

// Capitalize first letter
export const capitalize = (str: string): string => {
  return str.charAt(0).toUpperCase() + str.slice(1).toLowerCase();
};

// Format percentage
export const formatPercentage = (value: number): string => {
  return `${Math.round(value)}%`;
};

// Get random Pokemon image placeholder
export const getPokemonImagePlaceholder = (nationalDex: number): string => {
  // Using a placeholder service that generates Pokemon-style images
  return `https://raw.githubusercontent.com/PokeAPI/sprites/master/sprites/pokemon/${nationalDex}.png`;
};

// Truncate text
export const truncateText = (text: string, maxLength: number): string => {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength) + '...';
};

// Debounce function for search
export const debounce = <T extends (...args: any[]) => any>(
  func: T,
  wait: number
): ((...args: Parameters<T>) => void) => {
  let timeout: NodeJS.Timeout;
  return (...args: Parameters<T>) => {
    clearTimeout(timeout);
    timeout = setTimeout(() => func(...args), wait);
  };
};