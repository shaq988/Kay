# Kay

A FastAPI application with React frontend and Vercel Web Analytics integration.

## Quick Start

### Prerequisites

- Python 3.9+
- Node.js 18+ (for frontend)
- A Vercel account (for analytics)

### Installation

1. Install frontend dependencies:
```bash
npm install
```

2. Install Python dependencies:
```bash
pip install -r requirements.txt
```

### Development

1. Build the frontend:
```bash
npm run build
```

2. Run the FastAPI server:
```bash
python main.py
```

The application will be available at `http://localhost:8000`

### Production Build

```bash
npm run build
vercel deploy
```

## Vercel Web Analytics

This project includes Vercel Web Analytics integration. Here's how to set it up:

### 1. Enable Web Analytics in Vercel

- Go to your [Vercel dashboard](https://vercel.com/dashboard)
- Select your project
- Click the **Analytics** tab
- Click **Enable**

### 2. Deploy to Vercel

The `@vercel/analytics` package is already added to `package.json`. When you deploy:

```bash
vercel deploy
```

The analytics tracking script will be automatically included in the build.

### 3. Verify Analytics is Working

After deployment, check your browser's Network tab:
- Look for requests to `/_vercel/insights/view`
- This confirms the analytics script is running

### 4. View Your Data

Once visitors start using your site:
1. Go to your Vercel dashboard
2. Select your project
3. Click the **Analytics** tab
4. You'll see visitor data, page views, and other metrics

## Project Structure

```
.
├── main.py                 # FastAPI backend
├── package.json            # Frontend dependencies & scripts
├── index.html              # HTML entry point
├── src/
│   ├── App.tsx            # Main React component with Analytics
│   ├── App.css            # Styling
│   ├── main.tsx           # React entry point
│   └── index.css          # Global styles
├── vite.config.ts         # Vite configuration
├── tsconfig.json          # TypeScript configuration
├── requirements.txt       # Python dependencies
├── pyproject.toml         # Python project configuration
└── vercel.json            # Vercel deployment configuration
```

## API Endpoints

- `GET /` - Serves the frontend application
- `GET /api/health` - Health check endpoint
- `GET /api/info` - Application information

## Features

- ⚡ **FastAPI Backend** - Modern, fast Python web framework
- ⚛️ **React Frontend** - Interactive user interface with TypeScript
- 📊 **Vercel Web Analytics** - Built-in analytics tracking
- 🚀 **Ready for Vercel** - One-click deployment to Vercel
- 🎨 **Responsive Design** - Works on desktop and mobile

## Analytics Configuration

The analytics integration in this project:

1. Uses `@vercel/analytics/react` component for automatic route tracking
2. Works seamlessly with Vercel's infrastructure
3. Requires no additional configuration after deployment
4. Automatically collects:
   - Page views
   - Web vitals
   - User interactions
   - Device and browser information

## Environment Variables

See `.env.example` for available configuration options.

## Deployment

### Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel deploy

# Follow the prompts to link your project
```

### Deploy Manually

```bash
# Build frontend
npm run build

# Build/package backend
pip install -r requirements.txt

# Deploy with your preferred hosting service
```

## Documentation

- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [React Documentation](https://react.dev/)
- [Vercel Web Analytics Guide](https://vercel.com/docs/analytics)
- [Vite Documentation](https://vitejs.dev/)

## License

MIT

## Next Steps

After deploying to Vercel:

1. Monitor your analytics in the Vercel dashboard
2. Add custom events to track specific user interactions
3. Explore filtering and segmentation in the analytics dashboard
4. Read about [privacy and compliance](https://vercel.com/docs/analytics/privacy-policy)
