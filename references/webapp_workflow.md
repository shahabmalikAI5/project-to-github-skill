# Web Application Workflow

Complete workflow for uploading web applications to GitHub.

## Detection

Recognized by:
- `index.html` or `index.tsx` (entry points)
- Framework configs: `package.json`, `vite.config.js`, `webpack.config.js`
- Frontend frameworks: React, Vue, Angular, Svelte
- `src/` directory with JSX/TSX/Vue files
- `public/` or `static/` directory for assets
- Build scripts in package.json

## Analysis

For web apps, the skill analyzes:

1. **Framework type**
   - React, Vue, Angular, Svelte, etc.
   - Version and key dependencies
   - Build tool (Vite, Webpack, etc.)

2. **Application structure**
   - Components and their purposes
   - State management
   - Routing structure
   - API integration

3. **Features**
   - What the app does
   - Key user interactions
   - Data models

4. **Deployment readiness**
   - Build process
   - Environment variables
   - Deployment targets

## Naming Suggestions

**Web app naming patterns:**

- `app` → `task-management-app`, `weather-dashboard`, `note-taking-app`
- `project` → `real-time-chat`, `expense-tracker`, `portfolio-generator`
- `web` → `markdown-editor`, `diagram-builder`, `data-visualizer`

## Documentation Generated

### README.md
```markdown
# App Name

Brief description and purpose of the web app.

## Features

- Feature 1
- Feature 2
- Feature 3

## Demo

Live demo: [Link to deployed app]

Screenshot:
[App screenshot]

## Getting Started

### Prerequisites
- Node.js 16+
- npm or yarn

### Installation
```bash
npm install
npm run dev
```

Visit http://localhost:5173

### Build
```bash
npm run build
npm run preview
```

## Architecture

- **Frontend:** React 18 + TypeScript
- **State:** Redux Toolkit
- **Styling:** Tailwind CSS
- **Build:** Vite

## Project Structure
```
src/
├── components/   # React components
├── pages/        # Page components
├── hooks/        # Custom hooks
├── store/        # Redux store
├── utils/        # Utilities
└── App.tsx       # Root component
```

## Development

- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run lint` - Check code style
- `npm run test` - Run tests

## Deployment

Deploying to [Vercel/Netlify/etc]:
[Deployment instructions]

## Environment Variables

Create `.env.local`:
```
VITE_API_URL=http://localhost:3000
VITE_API_KEY=your-key
```

## Contributing

Guidelines for contributing to development.

## License
MIT
```

### DEPLOYMENT.md
```markdown
# Deployment Guide

## Vercel

1. Connect GitHub account
2. Select repository
3. Configure environment variables
4. Deploy

Auto-deploys on `main` branch pushes.

## Netlify

```bash
npm run build
netlify deploy --prod --dir=dist
```

## Docker

```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci
COPY . .
RUN npm run build
EXPOSE 3000
CMD ["npm", "run", "start"]
```

Build and run:
```bash
docker build -t myapp .
docker run -p 3000:3000 myapp
```

## Environment Setup

Production variables:
```
VITE_API_URL=https://api.example.com
VITE_API_KEY=prod-key
```
```

## Intelligent Commits

Web apps are grouped by:

### Simple App (5-10 components)
```
Commit 1: Project setup
  - package.json and dependencies
  - Build configuration
  - Project structure

Commit 2: Core application
  - Main components
  - Pages and routing
  - Basic styling

Commit 3: Features and interactivity
  - API integration
  - State management
  - User interactions

Commit 4: Documentation and deployment
  - README and guides
  - Deployment configuration
```

### Full App (10+ components)
```
Commit 1: Project initialization
  - Framework setup
  - Dependencies
  - Build configuration

Commit 2: Core UI components
  - Layout components
  - Navigation
  - Common UI patterns

Commit 3: Page components and routing
  - Page-level components
  - Router configuration
  - Layout integration

Commit 4: State management and hooks
  - Redux store or state management
  - Custom hooks
  - Utilities

Commit 5: API integration and features
  - API client
  - Data fetching
  - Feature implementations

Commit 6: Styling and theming
  - Tailwind configuration
  - Theme system
  - Responsive design

Commit 7: Documentation and deployment
  - README with setup
  - Deployment guides
  - Contributing guidelines
```

## Example Commit Messages

```
feat: Initialize React app with Vite

- React 18 + TypeScript setup
- Tailwind CSS configuration
- Project structure with src/components
- Package.json with dependencies

Establish foundation for web app.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

feat: Add core components and routing

- Header, Footer, Navigation components
- Main layout structure
- React Router setup
- Home, About, Contact pages

Create navigable app structure.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

feat: Add API integration and state management

- Fetch API for backend communication
- Redux store setup
- Actions and reducers
- Custom hooks for API calls

Connect frontend to backend.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add README and deployment guide

- Complete README with setup instructions
- Deployment guides for Vercel, Netlify, Docker
- Environment configuration
- Development workflow

Improve onboarding and deployment.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Web Apps:**
- `.gitignore`: Framework-specific (Node.js template)
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `web-app`, `react`/`vue`/framework, purpose-specific

## Web App .gitignore

```
# Dependencies
node_modules/
package-lock.json
yarn.lock

# Build
dist/
build/
.next/
out/

# IDE
.vscode/
.idea/
*.swp

# Environment
.env
.env.local
.env.*.local

# OS
.DS_Store

# Testing
coverage/
.nyc_output/

# Logs
*.log
npm-debug.log
```

## Workflow Summary

```
Web App Upload Flow:
  1. Detect: Identify framework (React, Vue, etc.)
  2. Analyze: Review structure, components, routing
  3. Suggest: 5 app names based on purpose
  4. Rename: App folder
  5. Generate: README with setup, DEPLOYMENT guide
  6. Initialize: git init
  7. Smart Commits: Setup → Components → Routing → API → Styling → Docs
  8. Create: GitHub repo
  9. Configure: Framework .gitignore
  10. Push: Full application
  11. Success: Show GitHub URL with demo link
```

## Publishing Options

After uploading to GitHub:

1. **Deploy to Vercel** - Optimal for React/Next.js
2. **Deploy to Netlify** - Great for any static site
3. **Docker** - For full control and custom deployment
4. **GitHub Pages** - Free static hosting

## Common Web App Issues

**Issue:** Slow build times
**Solution:** Optimize dependencies, use code splitting

**Issue:** Large bundle size
**Solution:** Lazy load components, tree-shake unused code

**Issue:** Hard to deploy
**Solution:** Document deployment clearly, use environment variables

**Issue:** No API documentation
**Solution:** Clearly document API endpoints and data models

## Next Steps After Upload

1. Setup continuous deployment (auto-deploy on push)
2. Add automated testing and CI/CD
3. Setup monitoring and error tracking
4. Create demo instance
5. Gather user feedback and iterate
