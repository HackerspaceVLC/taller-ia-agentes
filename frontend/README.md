# Task Manager - Hackerspace Valencia

A modern, full-stack Task Manager application built with React, TypeScript, and Vite. This frontend connects to a FastAPI backend to provide a complete task management solution.

## Features

- Create, read, update, and delete tasks
- Toggle task completion status
- Real-time task statistics (total, completed, pending)
- Clean, minimalist UI with Hackerspace Valencia branding
- Responsive design for mobile and desktop
- Type-safe TypeScript implementation
- Error handling and loading states
- Professional animations and hover effects

## Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Vite** - Build tool and dev server
- **CSS3** - Custom styling with CSS variables
- **FastAPI Backend** - RESTful API (runs on http://localhost:8000)

## Prerequisites

Before you begin, ensure you have the following installed:

- **Node.js** (v18 or higher) - [Download here](https://nodejs.org/)
- **npm** (comes with Node.js) or **yarn**
- **Backend API** running on `http://localhost:8000`

## Installation

1. **Clone the repository** (if you haven't already):
   ```bash
   git clone https://github.com/HackerspaceVLC/taller-ia-agentes.git
   cd taller-ia-agentes/frontend
   ```

2. **Install dependencies**:
   ```bash
   npm install
   ```

3. **Create environment file** (optional):
   ```bash
   cp .env.example .env
   ```

   Update `.env` if needed:
   ```
   VITE_API_URL=http://localhost:8000
   ```

## Running the Application

### Start the Backend API

Before starting the frontend, make sure the backend API is running:

```bash
# Navigate to backend directory
cd ../backend

# Start the FastAPI server
uvicorn main:app --reload
```

The backend should be running on `http://localhost:8000`. You can verify by visiting:
- API Docs: http://localhost:8000/docs
- Health Check: http://localhost:8000/health

### Start the Frontend Development Server

```bash
# In the frontend directory
npm run dev
```

The application will be available at `http://localhost:5173`

## Available Scripts

- `npm run dev` - Start development server with hot reload
- `npm run build` - Build for production
- `npm run preview` - Preview production build locally
- `npm run lint` - Run ESLint to check code quality

## Project Structure

```
frontend/
├── src/
│   ├── types/
│   │   └── task.ts          # TypeScript interfaces
│   ├── App.tsx              # Main application component
│   ├── App.css              # Application styles
│   ├── main.tsx             # Application entry point
│   └── index.css            # Global styles
├── public/                  # Static assets
├── index.html               # HTML template
├── vite.config.ts           # Vite configuration with API proxy
├── tsconfig.json            # TypeScript configuration
└── package.json             # Project dependencies
```

## API Integration

The frontend communicates with the backend API through the following endpoints:

- `GET /tasks` - Fetch all tasks
- `GET /tasks/{id}` - Get a specific task
- `POST /tasks` - Create a new task
- `PUT /tasks/{id}` - Update a task
- `DELETE /tasks/{id}` - Delete a task

The Vite development server is configured with a proxy to forward API requests to `http://localhost:8000`.

## Design & Branding

The application uses the official Hackerspace Valencia color palette:

- **Primary Green**: `#A6CE39`
- **Green Dark**: `#8FB82E`
- **Orange Accent**: `#FF9933`
- **Background**: `#FAFAFA`
- **Text Dark**: `#2C2C2C`

The design features:
- Clean, minimalist interface
- Card-based layout
- Smooth animations and transitions
- Responsive design for all screen sizes
- Accessible button states and interactions

## Usage

### Creating a Task

1. Fill in the "Task title" field (required)
2. Optionally add a description
3. Click "Create Task"

### Completing a Task

- Click anywhere on the task card to toggle its completion status
- Completed tasks show a checkmark and strike-through text

### Deleting a Task

- Click the "×" button on the right side of any task card

### Viewing Statistics

The dashboard displays three key metrics:
- **Total**: Total number of tasks
- **Completed**: Number of completed tasks (green)
- **Pending**: Number of pending tasks (orange)

## Troubleshooting

### Backend Connection Issues

If you see "Failed to fetch tasks" errors:

1. Verify the backend is running on `http://localhost:8000`
2. Check the backend logs for errors
3. Visit `http://localhost:8000/docs` to ensure the API is accessible
4. Check the browser console for CORS or network errors

### Development Server Issues

If the dev server won't start:

1. Check if port 5173 is already in use
2. Clear node_modules and reinstall: `rm -rf node_modules package-lock.json && npm install`
3. Check for Node.js version compatibility (requires v18+)

### Build Issues

If the production build fails:

1. Run `npm run lint` to check for code issues
2. Ensure all TypeScript errors are resolved
3. Check for any missing dependencies

## Contributing

This project was built as part of the Hackerspace Valencia AI Agents workshop.

## Links

- **GitHub Repository**: https://github.com/HackerspaceVLC/taller-ia-agentes
- **API Documentation**: http://localhost:8000/docs (when backend is running)
- **Hackerspace Valencia**: https://hackvlc.es/

## License

This project is open source and available for educational purposes.

---

Built with React + TypeScript + Vite
