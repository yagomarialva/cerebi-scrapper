import React, { useState } from 'react';
import { useParams, Link } from 'react-router-dom';
import { ArrowLeftIcon, ShareIcon, TrashIcon } from '@heroicons/react/24/outline';
import { usePokemon, useDeletePokemon } from '../../hooks/usePokemon';
import {
  formatDexNumber,
  formatPokemonName,
  getPokemonImagePlaceholder,
  calculateTotalStats,
  formatDate,
  capitalize,
} from '../../utils/helpers';
import TypeBadge from '../common/TypeBadge';
import StatBar from './StatBar';
import LoadingSpinner from '../common/LoadingSpinner';
import ErrorMessage from '../common/ErrorMessage';

const PokemonDetail: React.FC = () => {
  const { id } = useParams<{ id: string }>();
  const pokemonId = parseInt(id || '0', 10);
  const [activeTab, setActiveTab] = useState<'stats' | 'moves' | 'evolution' | 'breeding'>('stats');
  
  const { data: pokemon, isLoading, error, refetch } = usePokemon(pokemonId);
  const deleteMutation = useDeletePokemon();

  const handleDelete = async () => {
    if (window.confirm('Are you sure you want to delete this Pokémon?')) {
      try {
        await deleteMutation.mutateAsync(pokemonId);
        // Navigate back to list after deletion
        window.history.back();
      } catch (error) {
        alert('Failed to delete Pokémon');
      }
    }
  };

  if (isLoading) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="flex justify-center py-12">
          <LoadingSpinner size="lg" />
        </div>
      </div>
    );
  }

  if (error) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <ErrorMessage
          title="Failed to load Pokémon"
          message={error.message || 'An error occurred while fetching Pokémon data.'}
          onRetry={() => refetch()}
        />
      </div>
    );
  }

  if (!pokemon) {
    return (
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <ErrorMessage
          title="Pokémon not found"
          message="The requested Pokémon could not be found."
        />
      </div>
    );
  }

  const totalStats = calculateTotalStats(pokemon.base_stats);
  const imageUrl = getPokemonImagePlaceholder(pokemon.national_dex);

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      {/* Header */}
      <div className="mb-8">
        <div className="flex items-center justify-between mb-4">
          <Link
            to="/"
            className="flex items-center space-x-2 text-pokemon-blue hover:text-blue-600 transition-colors duration-200"
          >
            <ArrowLeftIcon className="h-5 w-5" />
            <span>Back to List</span>
          </Link>
          
          <div className="flex space-x-2">
            <button
              onClick={() => navigator.share?.({ title: pokemon.name, url: window.location.href })}
              className="btn-secondary flex items-center space-x-2"
            >
              <ShareIcon className="h-4 w-4" />
              <span>Share</span>
            </button>
            <button
              onClick={handleDelete}
              disabled={deleteMutation.isLoading}
              className="bg-red-600 hover:bg-red-700 text-white font-semibold py-2 px-4 rounded-lg transition-colors duration-200 flex items-center space-x-2"
            >
              <TrashIcon className="h-4 w-4" />
              <span>Delete</span>
            </button>
          </div>
        </div>
      </div>

      {/* Main Content */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Left Column - Image and Basic Info */}
        <div className="lg:col-span-1">
          <div className="bg-white rounded-lg shadow-lg p-6 sticky top-8">
            <div className="text-center mb-6">
              <img
                src={imageUrl}
                alt={pokemon.name}
                className="w-48 h-48 object-contain bg-gray-50 rounded-lg mx-auto mb-4"
                onError={(e) => {
                  const target = e.target as HTMLImageElement;
                  target.src = `https://via.placeholder.com/192x192/f3f4f6/6b7280?text=${pokemon.national_dex}`;
                }}
              />
              
              <div className="mb-2">
                <span className="text-sm font-medium text-gray-500">
                  {formatDexNumber(pokemon.national_dex)}
                </span>
              </div>
              
              <h1 className="text-3xl font-bold text-gray-900 mb-4">
                {formatPokemonName(pokemon.name)}
              </h1>
              
              <div className="flex justify-center space-x-2 mb-6">
                {pokemon.types.map((type) => (
                  <TypeBadge key={type} type={type} className="text-lg px-4 py-2" />
                ))}
              </div>
            </div>

            {/* Basic Info */}
            <div className="space-y-3">
              <div className="flex justify-between">
                <span className="text-gray-600">Height:</span>
                <span className="font-medium">Unknown</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Weight:</span>
                <span className="font-medium">Unknown</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Base Experience:</span>
                <span className="font-medium">Unknown</span>
              </div>
              <div className="flex justify-between border-t pt-3">
                <span className="text-gray-600">Total Base Stats:</span>
                <span className="font-semibold text-pokemon-blue">{totalStats}</span>
              </div>
              <div className="flex justify-between">
                <span className="text-gray-600">Created:</span>
                <span className="font-medium text-sm">{formatDate(pokemon.created_at)}</span>
              </div>
            </div>

            {/* Abilities */}
            <div className="mt-6 pt-6 border-t">
              <h3 className="font-semibold text-gray-900 mb-3">Abilities</h3>
              <div className="space-y-2">
                {pokemon.abilities.map((ability, index) => (
                  <div key={index} className="flex items-center justify-between">
                    <span className="text-gray-700">{ability.name}</span>
                    {ability.hidden && (
                      <span className="text-xs bg-purple-100 text-purple-800 px-2 py-1 rounded">
                        Hidden
                      </span>
                    )}
                  </div>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Right Column - Detailed Info */}
        <div className="lg:col-span-2">
          {/* Tabs */}
          <div className="bg-white rounded-lg shadow-lg">
            <div className="border-b border-gray-200">
              <nav className="flex space-x-8 px-6">
                {[
                  { key: 'stats', label: 'Base Stats' },
                  { key: 'moves', label: 'Moves' },
                  { key: 'evolution', label: 'Evolution' },
                  { key: 'breeding', label: 'Breeding' },
                ].map((tab) => (
                  <button
                    key={tab.key}
                    onClick={() => setActiveTab(tab.key as any)}
                    className={`py-4 text-sm font-medium border-b-2 transition-colors duration-200 ${
                      activeTab === tab.key
                        ? 'border-pokemon-blue text-pokemon-blue'
                        : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
                    }`}
                  >
                    {tab.label}
                  </button>
                ))}
              </nav>
            </div>

            <div className="p-6">
              {/* Stats Tab */}
              {activeTab === 'stats' && (
                <div className="space-y-4">
                  <h2 className="text-xl font-semibold text-gray-900 mb-6">Base Stats</h2>
                  <StatBar statName="HP" statValue={pokemon.base_stats.hp} maxValue={255} />
                  <StatBar statName="Attack" statValue={pokemon.base_stats.attack} maxValue={190} />
                  <StatBar statName="Defense" statValue={pokemon.base_stats.defense} maxValue={230} />
                  <StatBar statName="Sp. Attack" statValue={pokemon.base_stats.sp_attack} maxValue={194} />
                  <StatBar statName="Sp. Defense" statValue={pokemon.base_stats.sp_defense} maxValue={230} />
                  <StatBar statName="Speed" statValue={pokemon.base_stats.speed} maxValue={180} />
                  <div className="pt-4 border-t">
                    <StatBar statName="Total" statValue={totalStats} maxValue={720} />
                  </div>
                </div>
              )}

              {/* Moves Tab */}
              {activeTab === 'moves' && (
                <div>
                  <h2 className="text-xl font-semibold text-gray-900 mb-6">Moves</h2>
                  {pokemon.moves && Object.keys(pokemon.moves).length > 0 ? (
                    <div className="space-y-6">
                      {Object.entries(pokemon.moves).map(([category, moves]) => (
                        <div key={category}>
                          <h3 className="text-lg font-medium text-gray-800 mb-3 capitalize">
                            {category.replace('_', ' ')} Moves
                          </h3>
                          <div className="grid grid-cols-1 md:grid-cols-2 gap-2">
                            {moves?.map((move: any, index: number) => (
                              <div key={index} className="bg-gray-50 p-3 rounded-lg">
                                <div className="flex justify-between items-start">
                                  <span className="font-medium text-gray-900">{move.name}</span>
                                  {move.level && (
                                    <span className="text-xs bg-blue-100 text-blue-800 px-2 py-1 rounded">
                                      Lv. {move.level}
                                    </span>
                                  )}
                                </div>
                                {move.type && (
                                  <span className="text-sm text-gray-600">{move.type}</span>
                                )}
                              </div>
                            ))}
                          </div>
                        </div>
                      ))}
                    </div>
                  ) : (
                    <p className="text-gray-500">No move data available.</p>
                  )}
                </div>
              )}

              {/* Evolution Tab */}
              {activeTab === 'evolution' && (
                <div>
                  <h2 className="text-xl font-semibold text-gray-900 mb-6">Evolution Chain</h2>
                  {pokemon.evolution_details && (
                    <div className="space-y-4">
                      {pokemon.evolution_details.pre_evolution && (
                        <div className="bg-gray-50 p-4 rounded-lg">
                          <h3 className="font-medium text-gray-800 mb-2">Evolves From</h3>
                          <p className="text-gray-600">{pokemon.evolution_details.pre_evolution}</p>
                        </div>
                      )}
                      
                      {pokemon.evolution_details.evolution_method && (
                        <div className="bg-gray-50 p-4 rounded-lg">
                          <h3 className="font-medium text-gray-800 mb-2">Evolution Method</h3>
                          <p className="text-gray-600">{pokemon.evolution_details.evolution_method}</p>
                        </div>
                      )}
                      
                      {pokemon.evolution_details.next_evolutions && pokemon.evolution_details.next_evolutions.length > 0 && (
                        <div className="bg-gray-50 p-4 rounded-lg">
                          <h3 className="font-medium text-gray-800 mb-2">Evolves Into</h3>
                          <div className="space-y-2">
                            {pokemon.evolution_details.next_evolutions.map((evolution, index) => (
                              <div key={index} className="flex justify-between">
                                <span className="text-gray-600">{evolution.name}</span>
                                <span className="text-sm text-gray-500">{evolution.method}</span>
                              </div>
                            ))}
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                  {!pokemon.evolution_details && (
                    <p className="text-gray-500">No evolution data available.</p>
                  )}
                </div>
              )}

              {/* Breeding Tab */}
              {activeTab === 'breeding' && (
                <div>
                  <h2 className="text-xl font-semibold text-gray-900 mb-6">Breeding Information</h2>
                  {pokemon.breeding_info && (
                    <div className="space-y-4">
                      <div className="bg-gray-50 p-4 rounded-lg">
                        <h3 className="font-medium text-gray-800 mb-2">Egg Groups</h3>
                        <div className="flex flex-wrap gap-2">
                          {pokemon.breeding_info.egg_groups?.map((group, index) => (
                            <span key={index} className="bg-green-100 text-green-800 px-3 py-1 rounded-full text-sm">
                              {group}
                            </span>
                          ))}
                        </div>
                      </div>
                      
                      <div className="bg-gray-50 p-4 rounded-lg">
                        <h3 className="font-medium text-gray-800 mb-2">Hatch Cycles</h3>
                        <p className="text-gray-600">{pokemon.breeding_info.hatch_cycles}</p>
                      </div>
                      
                      {pokemon.breeding_info.gender_ratio && (
                        <div className="bg-gray-50 p-4 rounded-lg">
                          <h3 className="font-medium text-gray-800 mb-2">Gender Ratio</h3>
                          <div className="flex items-center space-x-4">
                            <div className="flex items-center space-x-2">
                              <span className="text-blue-600">♂</span>
                              <span>{pokemon.breeding_info.gender_ratio.male}%</span>
                            </div>
                            <div className="flex items-center space-x-2">
                              <span className="text-pink-600">♀</span>
                              <span>{pokemon.breeding_info.gender_ratio.female}%</span>
                            </div>
                          </div>
                        </div>
                      )}
                    </div>
                  )}
                  {!pokemon.breeding_info && (
                    <p className="text-gray-500">No breeding data available.</p>
                  )}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  );
};

export default PokemonDetail;