"""
FastAPI application with Vercel Speed Insights integration.

This module demonstrates how to integrate Vercel Speed Insights into a FastAPI application.
Speed Insights tracks Core Web Vitals and other performance metrics.
"""

from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI(title="Kay - Speed Insights Demo", version="1.0.0")


@app.get("/", response_class=HTMLResponse)
async def home():
    """
    Serve the home page with Vercel Speed Insights integrated.
    
    The Speed Insights tracking script is injected into the HTML response
    following the documentation at https://vercel.com/docs/speed-insights/getting-started
    """
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Kay - FastAPI with Speed Insights</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
                    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
                    sans-serif;
                -webkit-font-smoothing: antialiased;
                -moz-osx-font-smoothing: grayscale;
                background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                padding: 20px;
            }
            
            .container {
                background: white;
                border-radius: 10px;
                box-shadow: 0 20px 60px rgba(0, 0, 0, 0.3);
                padding: 40px;
                max-width: 600px;
                width: 100%;
            }
            
            h1 {
                color: #333;
                margin-bottom: 10px;
                font-size: 2.5em;
            }
            
            .subtitle {
                color: #666;
                font-size: 1.1em;
                margin-bottom: 30px;
            }
            
            .info-section {
                background: #f5f5f5;
                padding: 20px;
                border-radius: 8px;
                margin-bottom: 20px;
                border-left: 4px solid #667eea;
            }
            
            .info-section h2 {
                color: #333;
                font-size: 1.2em;
                margin-bottom: 10px;
            }
            
            .info-section p {
                color: #666;
                line-height: 1.6;
                margin-bottom: 10px;
            }
            
            .info-section code {
                background: white;
                padding: 2px 6px;
                border-radius: 4px;
                font-family: 'Courier New', monospace;
                color: #764ba2;
            }
            
            .endpoint-list {
                list-style: none;
                margin-top: 10px;
            }
            
            .endpoint-list li {
                padding: 8px 0;
                color: #666;
            }
            
            .endpoint-list li:before {
                content: "→ ";
                color: #667eea;
                font-weight: bold;
                margin-right: 8px;
            }
            
            .endpoint-list code {
                background: white;
                padding: 2px 6px;
                border-radius: 4px;
                font-family: 'Courier New', monospace;
                color: #764ba2;
            }
            
            .footer {
                margin-top: 30px;
                text-align: center;
                color: #999;
                font-size: 0.9em;
            }
            
            .footer a {
                color: #667eea;
                text-decoration: none;
            }
            
            .footer a:hover {
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>🚀 Kay</h1>
            <p class="subtitle">FastAPI with Vercel Speed Insights</p>
            
            <div class="info-section">
                <h2>About This Project</h2>
                <p>
                    This is a FastAPI application integrated with 
                    <strong>Vercel Speed Insights</strong>, which tracks your application's 
                    Core Web Vitals and performance metrics.
                </p>
            </div>
            
            <div class="info-section">
                <h2>Available Endpoints</h2>
                <ul class="endpoint-list">
                    <li><code>GET /</code> - This home page</li>
                    <li><code>GET /health</code> - Health check endpoint</li>
                    <li><code>GET /docs</code> - Interactive API documentation (Swagger UI)</li>
                    <li><code>GET /redoc</code> - Alternative API documentation (ReDoc)</li>
                </ul>
            </div>
            
            <div class="info-section">
                <h2>Speed Insights Integration</h2>
                <p>
                    Speed Insights has been integrated using the HTML/browser script approach. 
                    The tracking script <code>/_vercel/speed-insights/script.js</code> is loaded 
                    on this page.
                </p>
                <p>
                    To view your performance metrics, visit your Vercel dashboard and check the 
                    Speed Insights tab after deploying this application to Vercel.
                </p>
            </div>
            
            <div class="footer">
                <p>Learn more about Speed Insights: 
                    <a href="https://vercel.com/docs/speed-insights" target="_blank">
                        vercel.com/docs/speed-insights
                    </a>
                </p>
            </div>
        </div>

        <!-- Vercel Speed Insights Integration -->
        <!-- Based on: https://vercel.com/docs/speed-insights/getting-started -->
        <script>
            window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
        </script>
        <script defer src="/_vercel/speed-insights/script.js"></script>
    </body>
    </html>
    """


@app.get("/health")
async def health_check():
    """
    Health check endpoint for monitoring application status.
    
    Returns:
        dict: Status of the application
    """
    return {
        "status": "healthy",
        "service": "Kay FastAPI Application",
        "version": "1.0.0"
    }


@app.get("/api/metrics", response_class=HTMLResponse)
async def metrics():
    """
    Endpoint to view performance metrics with Speed Insights documentation.
    """
    return """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Speed Insights Metrics - Kay</title>
        <style>
            * {
                margin: 0;
                padding: 0;
                box-sizing: border-box;
            }
            
            body {
                font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen',
                    'Ubuntu', 'Cantarell', 'Fira Sans', 'Droid Sans', 'Helvetica Neue',
                    sans-serif;
                background: #f5f5f5;
                padding: 20px;
            }
            
            .container {
                max-width: 800px;
                margin: 0 auto;
                background: white;
                border-radius: 8px;
                padding: 30px;
                box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
            }
            
            h1 {
                color: #333;
                margin-bottom: 20px;
            }
            
            .section {
                margin-bottom: 30px;
            }
            
            .section h2 {
                color: #667eea;
                font-size: 1.3em;
                margin-bottom: 15px;
                border-bottom: 2px solid #667eea;
                padding-bottom: 10px;
            }
            
            .metric {
                background: #f9f9f9;
                padding: 15px;
                margin-bottom: 10px;
                border-radius: 6px;
                border-left: 4px solid #667eea;
            }
            
            .metric h3 {
                color: #333;
                font-size: 1em;
                margin-bottom: 5px;
            }
            
            .metric p {
                color: #666;
                font-size: 0.95em;
                line-height: 1.5;
            }
            
            .link-button {
                display: inline-block;
                background: #667eea;
                color: white;
                padding: 10px 20px;
                border-radius: 6px;
                text-decoration: none;
                margin-top: 10px;
            }
            
            .link-button:hover {
                background: #764ba2;
            }
            
            .back-link {
                color: #667eea;
                text-decoration: none;
                font-size: 0.9em;
                margin-bottom: 20px;
                display: inline-block;
            }
            
            .back-link:hover {
                text-decoration: underline;
            }
        </style>
    </head>
    <body>
        <div class="container">
            <a href="/" class="back-link">← Back to Home</a>
            
            <h1>📊 Vercel Speed Insights Metrics</h1>
            
            <div class="section">
                <h2>Core Web Vitals</h2>
                <div class="metric">
                    <h3>Largest Contentful Paint (LCP)</h3>
                    <p>Measures loading performance. Good target: under 2.5 seconds</p>
                </div>
                <div class="metric">
                    <h3>First Input Delay (FID)</h3>
                    <p>Measures interactivity. Good target: under 100 milliseconds</p>
                </div>
                <div class="metric">
                    <h3>Cumulative Layout Shift (CLS)</h3>
                    <p>Measures visual stability. Good target: under 0.1</p>
                </div>
            </div>
            
            <div class="section">
                <h2>Getting Started with Speed Insights</h2>
                <div class="metric">
                    <h3>Step 1: Enable Speed Insights</h3>
                    <p>On your Vercel dashboard, select your project and enable Speed Insights from the Speed Insights tab.</p>
                </div>
                <div class="metric">
                    <h3>Step 2: Deploy to Vercel</h3>
                    <p>Deploy your FastAPI application to Vercel. After deployment, Speed Insights will automatically track your metrics.</p>
                </div>
                <div class="metric">
                    <h3>Step 3: View Your Data</h3>
                    <p>Once users visit your application, you'll see metrics appear in your Vercel dashboard.</p>
                </div>
            </div>
            
            <div class="section">
                <h2>Learn More</h2>
                <a href="https://vercel.com/docs/speed-insights" class="link-button">Speed Insights Documentation</a>
                <a href="https://vercel.com/docs/speed-insights/metrics" class="link-button">Learn About Metrics</a>
            </div>
        </div>

        <!-- Vercel Speed Insights Integration -->
        <script>
            window.si = window.si || function () { (window.siq = window.siq || []).push(arguments); };
        </script>
        <script defer src="/_vercel/speed-insights/script.js"></script>
    </body>
    </html>
    """


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
