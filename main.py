from fastapi import FastAPI
from fastapi.responses import HTMLResponse

app = FastAPI()

@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <html>
        <body>
            <h1>🎉 My First Deployment</h1>
            <p>Successfully deployed using:</p>
            <ul>
                <li>FastAPI</li>
                <li>Docker</li>
                <li>GitHub</li>
                <li>Render</li>
            </ul>
        </body>
    </html>
    """