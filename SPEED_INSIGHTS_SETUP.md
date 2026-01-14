# Vercel Speed Insights Setup for FastAPI

This document provides detailed instructions for integrating Vercel Speed Insights into this FastAPI application.

## Overview

Vercel Speed Insights tracks your application's performance metrics, including Core Web Vitals (LCP, FID, CLS). This setup demonstrates how to integrate Speed Insights into a FastAPI application.

## Prerequisites

- A Vercel account ([sign up for free](https://vercel.com/signup))
- A Vercel project ([create a new project](https://vercel.com/new))
- The Vercel CLI installed

To install Vercel CLI:
```bash
pip install vercel
# or
npm install vercel
```

## Quick Start

### 1. Enable Speed Insights in Vercel Dashboard

1. Go to your [Vercel dashboard](/dashboard)
2. Select your Kay project
3. Navigate to the **Speed Insights** tab
4. Click **Enable**

> **Note:** Enabling Speed Insights will add new routes (scoped at `/_vercel/speed-insights/*`) after your next deployment.

### 2. Set Up Dependencies

The FastAPI application is already configured with Speed Insights. The tracking script is integrated into the HTML templates.

### 3. Deploy to Vercel

Deploy your application using the Vercel CLI:

```bash
vercel deploy
```

Or connect your Git repository to Vercel for automatic deployments.

### 4. View Your Metrics

Once your app is deployed:

1. Visit your application to generate traffic
2. Return to your [Vercel dashboard](/dashboard)
3. Select your project
4. Click the **Speed Insights** tab
5. After a few hours of user traffic, you'll see metrics appear

## Implementation Details

### HTML Integration (Recommended for FastAPI)

Since FastAPI is a Python backend framework, Speed Insights is integrated using the HTML/browser script approach. The tracking script is injected into HTML responses:

```html
<script>
  window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
</script>
<script defer src="/_vercel/speed-insights/script.js"></script>
```

This approach:
- Works with any frontend served from your FastAPI application
- Tracks real user metrics automatically
- Sends data to Vercel via the `/_vercel/speed-insights/` endpoint

### Application Structure

- **main.py**: FastAPI application with Speed Insights integrated into HTML responses
- **requirements.txt**: Python dependencies
- **vercel.json**: Vercel deployment configuration

### Routes

- `GET /`: Home page with Speed Insights integration
- `GET /health`: Health check endpoint
- `GET /api/metrics`: Information about Speed Insights metrics
- `GET /docs`: Swagger UI documentation
- `GET /redoc`: ReDoc documentation

## Integration with Frontend Frameworks

If you're serving a frontend framework (React, Vue, Next.js, etc.) from FastAPI, you would typically:

1. Build your frontend
2. Serve it as static files from FastAPI
3. Inject the Speed Insights script in your frontend's root HTML/template

Example with static files:

```python
from fastapi.staticfiles import StaticFiles

app.mount("/static", StaticFiles(directory="static"), name="static")
```

Then ensure your HTML templates include the Speed Insights script.

## Core Web Vitals

The following metrics are tracked:

### Largest Contentful Paint (LCP)
- **What it measures**: Loading performance
- **Good target**: < 2.5 seconds
- **Optimization tips**: Optimize images, reduce CSS/JavaScript, enable caching

### First Input Delay (FID) / Interaction to Next Paint (INP)
- **What it measures**: Interactivity
- **Good target**: < 100 ms (FID) or < 200 ms (INP)
- **Optimization tips**: Defer non-critical JavaScript, break up long tasks

### Cumulative Layout Shift (CLS)
- **What it measures**: Visual stability
- **Good target**: < 0.1
- **Optimization tips**: Use fixed sizes for images/videos, avoid inserting content above existing content

## Privacy and Data Compliance

Vercel Speed Insights respects user privacy and complies with major data protection standards. Visit [Privacy and Compliance](/docs/speed-insights/privacy-policy) for detailed information.

## Troubleshooting

### Speed Insights Script Not Loading

1. Check that your app is deployed to Vercel (not running locally)
2. Verify Speed Insights is enabled in your project settings
3. Check browser console for errors
4. Ensure the HTML includes both the window.si function and the script tag

### No Metrics Appearing

1. Wait 24-48 hours after first deployment
2. Generate traffic to your application
3. Check that users are actually visiting the pages with Speed Insights integrated
4. Verify the script tag is present in the HTML sent to browsers

### Testing Locally

During local development, the `/_vercel/speed-insights/script.js` endpoint will not be available. The application will still function normally, but metrics won't be collected.

To test Speed Insights locally, you can:
- Use the Vercel CLI: `vercel dev`
- Deploy to a preview environment

## Next Steps

- [Learn how to use Speed Insights](/docs/speed-insights/package)
- [Explore all available metrics](/docs/speed-insights/metrics)
- [Review performance optimization tips](/docs/speed-insights)
- [Check limits and pricing](/docs/speed-insights/limits-and-pricing)

## Support

For additional help:
- [Vercel Speed Insights Documentation](https://vercel.com/docs/speed-insights)
- [FastAPI Documentation](https://fastapi.tiangolo.com/)
- [Vercel Support](https://vercel.com/support)
