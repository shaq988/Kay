# Vercel Web Analytics Integration Guide

This document describes how Vercel Web Analytics is integrated into the Kay project.

## Overview

Vercel Web Analytics is integrated into the React frontend of this FastAPI application. It automatically tracks page views, web vitals, and user interactions without requiring manual event tracking for basic functionality.

## Integration Points

### 1. Frontend - React Component

**File:** `src/App.tsx`

The `Analytics` component from `@vercel/analytics/react` is included at the root level:

```tsx
import { Analytics } from '@vercel/analytics/react';

function App() {
  return (
    <>
      <div>
        {/* Your app content */}
      </div>
      <Analytics />
    </>
  );
}
```

**Why this approach:**
- Automatic route detection and tracking
- Seamless integration with React
- No manual page view tracking needed
- Includes Web Vitals collection

### 2. Package Configuration

**File:** `package.json`

The `@vercel/analytics` package is included in dependencies:

```json
{
  "dependencies": {
    "@vercel/analytics": "^1.4.0"
  }
}
```

### 3. Vercel Deployment Configuration

**File:** `vercel.json`

Configuration for Vercel deployment includes analytics setup:

```json
{
  "env": {
    "VITE_ENABLE_ANALYTICS": "true"
  }
}
```

### 4. Backend - FastAPI

**File:** `main.py`

The FastAPI backend serves the built React frontend, making it compatible with Vercel's analytics:

```python
app.mount("/", StaticFiles(directory="dist", html=True), name="static")
```

## How It Works

1. **When you deploy to Vercel:**
   - The build process includes the Vercel analytics script
   - Routes are detected automatically by the Analytics component
   - API endpoints are created at `/_vercel/insights/*`

2. **On page visits:**
   - The Analytics component initializes
   - Web Vitals metrics are collected (LCP, FID, CLS, etc.)
   - Route changes are tracked
   - Events are sent to Vercel's insights service

3. **In the Vercel Dashboard:**
   - Aggregated metrics appear in the Analytics tab
   - You can view page-by-page data
   - Filter by device, browser, country, etc.
   - Export data for further analysis

## Enabling Analytics on Vercel

### Step 1: Dashboard Setup

1. Go to [vercel.com/dashboard](https://vercel.com/dashboard)
2. Select your project
3. Click the **Analytics** tab
4. Click **Enable** from the dialog

> **Note:** This adds new routes at `/_vercel/insights/*` after your next deployment.

### Step 2: Deploy

Deploy this project to Vercel:

```bash
npm install
npm run build
vercel deploy
```

### Step 3: Verify

After deployment, check your browser's Network tab:
- Visit your deployed site
- Open DevTools → Network tab
- Look for requests to `/_vercel/insights/view`
- You should see data being sent to Vercel

### Step 4: View Data

Once visitors arrive:
1. Go to your Vercel dashboard
2. Select your project
3. Click **Analytics**
4. After a few minutes, you'll see data appear

## What Gets Tracked

Vercel Web Analytics automatically collects:

### Page Performance
- **LCP** (Largest Contentful Paint) - Loading performance
- **FID** (First Input Delay) - Interactivity
- **CLS** (Cumulative Layout Shift) - Visual stability

### User Data
- Page views
- Unique visitors
- Page paths
- Referrers

### Environment Data
- Browser type and version
- Device type (mobile, desktop, tablet)
- Country/Region
- Operating system

## Advanced: Custom Events (Pro/Enterprise)

For Pro and Enterprise plans, you can track custom events:

```tsx
import { track } from '@vercel/analytics';

// Track button clicks
<button onClick={() => track('button-click')}>
  Click me
</button>

// Track form submissions
<form onSubmit={() => track('form-submitted')}>
  {/* form fields */}
</form>
```

See [Custom Events Documentation](https://vercel.com/docs/analytics/custom-events) for more details.

## Environment Variables

Key environment variables for analytics:

```bash
# In .env or vercel.json
VITE_ENABLE_ANALYTICS=true  # Enable/disable analytics
```

## Troubleshooting

### Analytics not showing data

1. **Check deployment:**
   - Ensure you deployed to Vercel (not elsewhere)
   - Run `vercel --list` to verify

2. **Verify in browser:**
   - Open DevTools Network tab
   - Look for `/_vercel/insights/view` requests
   - Check browser console for errors

3. **Wait for data:**
   - Initial data may take 5-10 minutes to appear
   - Ensure actual users are visiting the site

4. **Check Vercel project settings:**
   - Go to Analytics tab
   - Confirm it shows "Enabled"

### Analytics component errors

1. **Check imports:**
   ```tsx
   // Correct for React apps
   import { Analytics } from '@vercel/analytics/react';
   ```

2. **Verify package installed:**
   ```bash
   npm list @vercel/analytics
   ```

3. **Clear cache:**
   ```bash
   rm -rf node_modules dist
   npm install
   npm run build
   ```

## Performance Impact

Vercel Web Analytics has minimal performance impact:

- Script is deferred and non-blocking
- ~12 KB gzipped
- Batched data collection
- No impact on user-facing metrics for properly configured sites

## Privacy & Compliance

Vercel Web Analytics is:

- **Privacy-focused:** No cookies or personal data
- **GDPR compliant:** No consent banner needed
- **CCPA compatible:** No personal information collected
- **SOC 2 Type II certified**

See [Privacy Policy](https://vercel.com/docs/analytics/privacy-policy) for details.

## Next Steps

1. **Monitor Initial Data**
   - Check analytics dashboard after deployment
   - Verify Web Vitals are being collected

2. **Analyze Performance**
   - Identify pages with poor performance
   - Use data to optimize user experience

3. **Set Up Custom Events** (Pro/Enterprise)
   - Track important user interactions
   - Segment analytics by custom dimensions

4. **Explore Filtering**
   - Filter by device, browser, country
   - Compare time periods
   - Export data for reporting

## References

- [Vercel Web Analytics Docs](https://vercel.com/docs/analytics)
- [@vercel/analytics Package](https://www.npmjs.com/package/@vercel/analytics)
- [Web Vitals](https://web.dev/vitals/)
- [Analytics Limits & Pricing](https://vercel.com/docs/analytics/limits-and-pricing)
