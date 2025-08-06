import React, { useState } from 'react';
import { PlayIcon, ClockIcon, CheckCircleIcon, XCircleIcon } from '@heroicons/react/24/outline';
import { useStartScraping, useScrapingTasks } from '../../hooks/usePokemon';
import { getStatusColor, timeAgo, capitalize } from '../../utils/helpers';
import LoadingSpinner from '../common/LoadingSpinner';
import ErrorMessage from '../common/ErrorMessage';

const ScrapingInterface: React.FC = () => {
  const [scrapingForm, setScrapingForm] = useState({
    pokemon_name: '',
    national_dex: '',
    scrapeType: 'all' as 'all' | 'single' | 'dex',
  });

  const startScrapingMutation = useStartScraping();
  const { data: tasks, isLoading: tasksLoading, error: tasksError } = useScrapingTasks(20);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    
    try {
      const params: any = {};
      
      if (scrapingForm.scrapeType === 'single' && scrapingForm.pokemon_name) {
        params.pokemon_name = scrapingForm.pokemon_name;
      } else if (scrapingForm.scrapeType === 'dex' && scrapingForm.national_dex) {
        params.national_dex = parseInt(scrapingForm.national_dex, 10);
      }
      
      await startScrapingMutation.mutateAsync(params);
      
      // Reset form
      setScrapingForm({
        pokemon_name: '',
        national_dex: '',
        scrapeType: 'all',
      });
    } catch (error) {
      console.error('Failed to start scraping:', error);
    }
  };

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'pending':
        return <ClockIcon className="h-5 w-5 text-yellow-500" />;
      case 'running':
        return <LoadingSpinner size="sm" className="h-5 w-5" />;
      case 'completed':
        return <CheckCircleIcon className="h-5 w-5 text-green-500" />;
      case 'failed':
        return <XCircleIcon className="h-5 w-5 text-red-500" />;
      default:
        return <ClockIcon className="h-5 w-5 text-gray-500" />;
    }
  };

  return (
    <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-gray-900 mb-4">Scraping Management</h1>
        <p className="text-gray-600">
          Start new scraping tasks and monitor their progress in real-time
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
        {/* Start New Scraping Task */}
        <div className="bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-6">Start New Scraping Task</h2>
          
          <form onSubmit={handleSubmit} className="space-y-4">
            {/* Scrape Type */}
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Scraping Type
              </label>
              <div className="space-y-2">
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="scrapeType"
                    value="all"
                    checked={scrapingForm.scrapeType === 'all'}
                    onChange={(e) => setScrapingForm({ ...scrapingForm, scrapeType: e.target.value as any })}
                    className="mr-2"
                  />
                  <span>Scrape All Pokémon</span>
                </label>
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="scrapeType"
                    value="single"
                    checked={scrapingForm.scrapeType === 'single'}
                    onChange={(e) => setScrapingForm({ ...scrapingForm, scrapeType: e.target.value as any })}
                    className="mr-2"
                  />
                  <span>Scrape by Name</span>
                </label>
                <label className="flex items-center">
                  <input
                    type="radio"
                    name="scrapeType"
                    value="dex"
                    checked={scrapingForm.scrapeType === 'dex'}
                    onChange={(e) => setScrapingForm({ ...scrapingForm, scrapeType: e.target.value as any })}
                    className="mr-2"
                  />
                  <span>Scrape by National Dex</span>
                </label>
              </div>
            </div>

            {/* Pokemon Name Input */}
            {scrapingForm.scrapeType === 'single' && (
              <div>
                <label htmlFor="pokemon_name" className="block text-sm font-medium text-gray-700 mb-2">
                  Pokémon Name
                </label>
                <input
                  type="text"
                  id="pokemon_name"
                  value={scrapingForm.pokemon_name}
                  onChange={(e) => setScrapingForm({ ...scrapingForm, pokemon_name: e.target.value })}
                  placeholder="e.g., Pikachu"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pokemon-blue focus:border-transparent"
                  required
                />
              </div>
            )}

            {/* National Dex Input */}
            {scrapingForm.scrapeType === 'dex' && (
              <div>
                <label htmlFor="national_dex" className="block text-sm font-medium text-gray-700 mb-2">
                  National Dex Number
                </label>
                <input
                  type="number"
                  id="national_dex"
                  value={scrapingForm.national_dex}
                  onChange={(e) => setScrapingForm({ ...scrapingForm, national_dex: e.target.value })}
                  placeholder="e.g., 25"
                  min="1"
                  max="1010"
                  className="w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-pokemon-blue focus:border-transparent"
                  required
                />
              </div>
            )}

            <button
              type="submit"
              disabled={startScrapingMutation.isLoading}
              className="w-full btn-primary flex items-center justify-center space-x-2"
            >
              {startScrapingMutation.isLoading ? (
                <LoadingSpinner size="sm" />
              ) : (
                <PlayIcon className="h-4 w-4" />
              )}
              <span>
                {startScrapingMutation.isLoading ? 'Starting...' : 'Start Scraping'}
              </span>
            </button>

            {startScrapingMutation.error && (
              <ErrorMessage
                title="Failed to start scraping"
                message={startScrapingMutation.error.message}
                className="mt-4"
              />
            )}

            {startScrapingMutation.isSuccess && (
              <div className="mt-4 p-4 bg-green-50 border border-green-200 rounded-lg">
                <p className="text-green-800">Scraping task started successfully!</p>
              </div>
            )}
          </form>
        </div>

        {/* Recent Tasks */}
        <div className="bg-white rounded-lg shadow-lg p-6">
          <h2 className="text-xl font-semibold text-gray-900 mb-6">Recent Scraping Tasks</h2>
          
          {tasksError && (
            <ErrorMessage
              title="Failed to load tasks"
              message={tasksError.message}
            />
          )}

          {tasksLoading && (
            <div className="flex justify-center py-8">
              <LoadingSpinner size="md" />
            </div>
          )}

          {tasks && (
            <div className="space-y-3 max-h-96 overflow-y-auto">
              {tasks.length === 0 ? (
                <p className="text-gray-500 text-center py-8">No scraping tasks found.</p>
              ) : (
                tasks.map((task) => (
                  <div
                    key={task.id}
                    className="flex items-center justify-between p-4 border border-gray-200 rounded-lg hover:bg-gray-50 transition-colors duration-200"
                  >
                    <div className="flex items-center space-x-3">
                      {getStatusIcon(task.status)}
                      <div>
                        <div className="font-medium text-gray-900">
                          {task.pokemon_name ? `Scraping: ${task.pokemon_name}` : 'Scraping: All Pokémon'}
                        </div>
                        <div className="text-sm text-gray-500">
                          Task #{task.id} • {timeAgo(task.started_at)}
                        </div>
                      </div>
                    </div>
                    
                    <div className="text-right">
                      <span
                        className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium"
                        style={{
                          backgroundColor: `${getStatusColor(task.status)}20`,
                          color: getStatusColor(task.status),
                        }}
                      >
                        {capitalize(task.status)}
                      </span>
                      {task.error_message && (
                        <div className="text-xs text-red-600 mt-1 max-w-xs truncate">
                          {task.error_message}
                        </div>
                      )}
                    </div>
                  </div>
                ))
              )}
            </div>
          )}
        </div>
      </div>

      {/* Statistics */}
      {tasks && tasks.length > 0 && (
        <div className="mt-8 bg-white rounded-lg shadow-lg p-6">
          <h3 className="text-lg font-semibold text-gray-900 mb-4">Task Statistics</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
            {['pending', 'running', 'completed', 'failed'].map((status) => {
              const count = tasks.filter((task) => task.status === status).length;
              return (
                <div key={status} className="text-center p-4 bg-gray-50 rounded-lg">
                  <div
                    className="text-2xl font-bold mb-1"
                    style={{ color: getStatusColor(status) }}
                  >
                    {count}
                  </div>
                  <div className="text-sm text-gray-600 capitalize">{status}</div>
                </div>
              );
            })}
          </div>
        </div>
      )}
    </div>
  );
};

export default ScrapingInterface;