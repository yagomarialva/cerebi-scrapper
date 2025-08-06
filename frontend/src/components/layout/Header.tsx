import React from 'react';
import { Link, useLocation } from 'react-router-dom';
import { Bars3Icon, WrenchScrewdriverIcon } from '@heroicons/react/24/outline';
import { useApiStats, useHealthCheck } from '../../hooks/usePokemon';

const Header: React.FC = () => {
  const location = useLocation();
  const { data: stats } = useApiStats();
  const { data: health } = useHealthCheck();

  const navigation = [
    { name: 'Pokémon', href: '/', current: location.pathname === '/' },
    { name: 'Scraping', href: '/scraping', current: location.pathname === '/scraping' },
  ];

  return (
    <header className="bg-white shadow-sm border-b border-gray-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex justify-between items-center h-16">
          {/* Logo and Title */}
          <div className="flex items-center">
            <Link to="/" className="flex items-center space-x-3">
              <div className="w-8 h-8 bg-pokemon-blue rounded-lg flex items-center justify-center">
                <span className="text-white font-bold text-lg">P</span>
              </div>
              <div>
                <h1 className="text-xl font-bold text-gray-900">Pokémon Scraper</h1>
                <p className="text-xs text-gray-500">Serebii.net Data</p>
              </div>
            </Link>
          </div>

          {/* Navigation */}
          <nav className="hidden md:flex space-x-8">
            {navigation.map((item) => (
              <Link
                key={item.name}
                to={item.href}
                className={`px-3 py-2 rounded-md text-sm font-medium transition-colors duration-200 ${
                  item.current
                    ? 'bg-pokemon-blue text-white'
                    : 'text-gray-700 hover:text-pokemon-blue hover:bg-blue-50'
                }`}
              >
                {item.name}
              </Link>
            ))}
          </nav>

          {/* Status and Stats */}
          <div className="flex items-center space-x-4">
            {/* Stats */}
            {stats && (
              <div className="hidden sm:flex items-center space-x-4 text-sm text-gray-600">
                <div className="flex items-center space-x-1">
                  <span className="font-medium">{stats.total_pokemon}</span>
                  <span>Pokémon</span>
                </div>
                <div className="w-px h-4 bg-gray-300"></div>
                <div className="flex items-center space-x-1">
                  <span className="font-medium">{stats.recent_scraping_tasks}</span>
                  <span>Tasks</span>
                </div>
              </div>
            )}

            {/* Health Status */}
            <div className="flex items-center space-x-2">
              <div
                className={`w-2 h-2 rounded-full ${
                  health?.status === 'healthy' ? 'bg-green-500' : 'bg-red-500'
                }`}
              />
              <span className="text-xs text-gray-600 hidden sm:inline">
                {health?.status === 'healthy' ? 'Online' : 'Offline'}
              </span>
            </div>

            {/* Mobile menu button */}
            <button className="md:hidden p-2 rounded-md text-gray-400 hover:text-gray-500 hover:bg-gray-100">
              <Bars3Icon className="h-5 w-5" />
            </button>
          </div>
        </div>

        {/* Mobile Navigation */}
        <div className="md:hidden pb-4">
          <div className="flex space-x-1">
            {navigation.map((item) => (
              <Link
                key={item.name}
                to={item.href}
                className={`flex-1 text-center px-3 py-2 rounded-md text-sm font-medium transition-colors duration-200 ${
                  item.current
                    ? 'bg-pokemon-blue text-white'
                    : 'text-gray-700 hover:text-pokemon-blue hover:bg-blue-50'
                }`}
              >
                {item.name}
              </Link>
            ))}
          </div>
        </div>
      </div>
    </header>
  );
};

export default Header;