import React from 'react';
import { Link } from 'react-router-dom';
import { Pokemon } from '../../types/pokemon';
import { formatDexNumber, formatPokemonName, getPokemonImagePlaceholder, calculateTotalStats } from '../../utils/helpers';
import TypeBadge from '../common/TypeBadge';

interface PokemonCardProps {
  pokemon: Pokemon;
}

const PokemonCard: React.FC<PokemonCardProps> = ({ pokemon }) => {
  const totalStats = calculateTotalStats(pokemon.base_stats);
  const imageUrl = getPokemonImagePlaceholder(pokemon.national_dex);

  return (
    <Link to={`/pokemon/${pokemon.id}`} className="block">
      <div className="pokemon-card p-6 border border-gray-200">
        <div className="flex items-center justify-between mb-4">
          <span className="text-sm font-medium text-gray-500">
            {formatDexNumber(pokemon.national_dex)}
          </span>
          <div className="flex space-x-1">
            {pokemon.types.map((type) => (
              <TypeBadge key={type} type={type} />
            ))}
          </div>
        </div>

        <div className="flex items-center space-x-4">
          <img
            src={imageUrl}
            alt={pokemon.name}
            className="w-20 h-20 object-contain bg-gray-50 rounded-lg"
            onError={(e) => {
              const target = e.target as HTMLImageElement;
              target.src = `https://via.placeholder.com/80x80/f3f4f6/6b7280?text=${pokemon.national_dex}`;
            }}
          />
          
          <div className="flex-1">
            <h3 className="text-lg font-semibold text-gray-900 mb-2">
              {formatPokemonName(pokemon.name)}
            </h3>
            
            <div className="space-y-1 text-sm text-gray-600">
              <div className="flex justify-between">
                <span>HP:</span>
                <span className="font-medium">{pokemon.base_stats.hp}</span>
              </div>
              <div className="flex justify-between">
                <span>Attack:</span>
                <span className="font-medium">{pokemon.base_stats.attack}</span>
              </div>
              <div className="flex justify-between">
                <span>Defense:</span>
                <span className="font-medium">{pokemon.base_stats.defense}</span>
              </div>
              <div className="flex justify-between border-t pt-1 mt-2">
                <span className="font-medium">Total:</span>
                <span className="font-semibold text-pokemon-blue">{totalStats}</span>
              </div>
            </div>
          </div>
        </div>

        <div className="mt-4 pt-4 border-t border-gray-100">
          <div className="flex items-center justify-between text-sm text-gray-500">
            <span>
              {pokemon.abilities.length} {pokemon.abilities.length === 1 ? 'Ability' : 'Abilities'}
            </span>
            <span>
              {pokemon.alternate_forms.length > 0 && (
                `${pokemon.alternate_forms.length} Forms`
              )}
            </span>
          </div>
        </div>
      </div>
    </Link>
  );
};

export default PokemonCard;