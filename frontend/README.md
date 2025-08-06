# Pokemon Scraper Frontend

A modern React frontend for the Pokemon Scraper API. Built with TypeScript, Tailwind CSS, and React Query for a beautiful and responsive user experience.

## 🚀 Features

- **Beautiful UI**: Modern, responsive design with Tailwind CSS
- **Real-time Updates**: Live scraping task monitoring with React Query
- **Pokemon Browser**: Search, filter, and browse the complete Pokemon database
- **Detailed Views**: Comprehensive Pokemon information including stats, evolution, and moves
- **Scraping Management**: Easy-to-use interface for managing scraping tasks
- **Type Safety**: Full TypeScript support for better development experience
- **Optimized Performance**: Code splitting, lazy loading, and efficient caching

## 🛠️ Tech Stack

- **React 18**: Modern React with hooks and functional components
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **React Query**: Data fetching, caching, and synchronization
- **React Router**: Client-side routing
- **Axios**: HTTP client for API communication
- **Heroicons**: Beautiful SVG icons

## 🚀 Quick Start

### Using Docker (Recommended)

From the root directory:
```bash
# Start the complete application (backend + frontend)
docker-compose up --build

# Access the frontend at http://localhost:3000
```

### Local Development

1. **Install dependencies**:
   ```bash
   npm install
   ```

2. **Set up environment variables**:
   ```bash
   cp .env.example .env
   # Edit .env with your API URL (default: http://localhost:8000)
   ```

3. **Start the development server**:
   ```bash
   npm start
   ```

4. **Open your browser**:
   Visit http://localhost:3000

## 📁 Project Structure

```
src/
├── components/           # React components
│   ├── common/          # Reusable components
│   │   ├── ErrorMessage.tsx
│   │   ├── LoadingSpinner.tsx
│   │   └── TypeBadge.tsx
│   ├── layout/          # Layout components
│   │   └── Header.tsx
│   ├── pokemon/         # Pokemon-specific components
│   │   ├── PokemonCard.tsx
│   │   ├── PokemonDetail.tsx
│   │   ├── PokemonList.tsx
│   │   └── StatBar.tsx
│   └── scraping/        # Scraping interface
│       └── ScrapingInterface.tsx
├── hooks/               # Custom React hooks
│   └── usePokemon.ts    # Pokemon data hooks
├── services/            # API services
│   └── api.ts           # API client configuration
├── types/               # TypeScript type definitions
│   └── pokemon.ts       # Pokemon-related types
├── utils/               # Utility functions
│   └── helpers.ts       # Helper functions
├── App.tsx              # Main app component
├── index.tsx            # Entry point
└── index.css            # Global styles
```

## 🎨 Styling

This project uses Tailwind CSS for styling. The configuration includes:

- **Custom Colors**: Pokemon-themed color palette
- **Type Colors**: Specific colors for each Pokemon type
- **Component Classes**: Pre-defined utility classes for common components
- **Responsive Design**: Mobile-first responsive design

### Custom Tailwind Classes

- `.pokemon-card`: Styled Pokemon card with hover effects
- `.type-badge`: Pokemon type badge with appropriate colors
- `.stat-bar`: Animated stat bar for displaying Pokemon stats
- `.btn-primary` / `.btn-secondary`: Styled buttons

## 🔌 API Integration

The frontend communicates with the backend API using:

- **Axios**: HTTP client with request/response interceptors
- **React Query**: Data fetching, caching, and synchronization
- **Custom Hooks**: Abstracted API calls for clean component code

### Available Hooks

```typescript
// Pokemon data
const { data, isLoading, error } = usePokemonList(params);
const { data: pokemon } = usePokemon(id);
const { data: pokemon } = usePokemonByName(name);

// Scraping
const startScraping = useStartScraping();
const { data: tasks } = useScrapingTasks();

// System
const { data: stats } = useApiStats();
const { data: health } = useHealthCheck();
```

## 🏗️ Building for Production

### Local Build

```bash
# Build the application
npm run build

# The build folder will contain the optimized production build
```

### Docker Build

The production Docker image uses a multi-stage build:

1. **Build Stage**: Compiles the React application
2. **Serve Stage**: Serves the static files with Nginx

```bash
# Build the Docker image
docker build -t pokemon-frontend .

# Run the container
docker run -p 3000:80 pokemon-frontend
```

## 🧪 Testing

```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage

# Run tests in watch mode
npm test -- --watch
```

## 🔧 Environment Variables

- `REACT_APP_API_URL`: Backend API URL (default: http://localhost:8000)
- `NODE_ENV`: Environment (development/production)

## 📱 Features Overview

### Pokemon Browser
- **Search**: Find Pokemon by name or National Dex number
- **Filtering**: Filter by Pokemon type
- **Pagination**: Efficient pagination for large datasets
- **Responsive Grid**: Adaptive grid layout for different screen sizes

### Pokemon Details
- **Complete Information**: Stats, abilities, evolution, moves, and breeding info
- **Interactive Tabs**: Organized information in easy-to-navigate tabs
- **Visual Stats**: Animated stat bars with color coding
- **Type System**: Visual type indicators with proper colors

### Scraping Management
- **Task Creation**: Start scraping for all Pokemon or specific ones
- **Real-time Monitoring**: Live updates on scraping task progress
- **Task History**: View recent scraping tasks and their status
- **Error Handling**: Clear error messages and retry mechanisms

## 🎯 Performance Optimizations

- **Code Splitting**: Automatic code splitting with React Router
- **Image Optimization**: Lazy loading and fallback images
- **Caching**: Intelligent caching with React Query
- **Debounced Search**: Optimized search with debouncing
- **Memoization**: Optimized re-renders with React.memo and useMemo

## 🤝 Contributing

1. Follow the existing code style and conventions
2. Use TypeScript for all new components
3. Add proper prop types and interfaces
4. Include error handling and loading states
5. Test your changes thoroughly
6. Update documentation as needed

## 📄 License

This project is part of the Pokemon Scraper application and follows the same MIT License.