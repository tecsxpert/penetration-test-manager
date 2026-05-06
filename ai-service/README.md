# Penetration Test Manager - AI Service

The AI Service is a microservice built with Flask, designed to provide automated intelligence to the Penetration Test Manager platform using Groq (Llama-3).

## Features
- **`/describe`**: Generates detailed, professional descriptions for vulnerabilities.
- **`/recommend`**: Provides actionable mitigation strategies with priorities.
- **`/generate-report`**: Synthesizes an array of vulnerabilities into an executive summary report.
- **Redis Caching**: Enhances performance with 15-minute response caching.
- **Fallback System**: Ensures graceful degradation if the upstream AI service is unavailable.

## Prerequisites
- Python 3.11+
- Redis Server (optional, but recommended for caching)
- Groq API Key

## Setup & Installation

1. **Clone the repository and navigate to the `ai-service` directory**
   ```bash
   cd ai-service
   ```

2. **Create a virtual environment & install dependencies**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. **Environment Configuration**
   Create a `.env` file in the root of the `ai-service` directory:
   ```env
   GROQ_API_KEY=your_groq_api_key_here
   REDIS_URL=redis://localhost:6379/0
   FLASK_ENV=production
   ```

4. **Run the Application**
   ```bash
   # Development
   python app.py
   
   # Production
   gunicorn --bind 0.0.0.0:5000 app:create_app()
   ```

## API Documentation

### `POST /describe`
Analyzes a raw vulnerability finding and returns a structured description.
- **Body**: `{"vulnerability_input": "string"}`
- **Response**: JSON with `title`, `description`, `impact`, `severity`, `generated_at`.

### `POST /recommend`
Generates mitigation strategies for a vulnerability.
- **Body**: `{"vulnerability_description": "string"}`
- **Response**: JSON with an array of `recommendations` containing `action_type`, `description`, `priority`.

### `POST /generate-report`
Creates an executive summary from multiple findings.
- **Body**: `{"vulnerabilities": [{"title": "...", "severity": "..."}]}`
- **Response**: JSON with `title`, `summary`, `overview`, `key_items`, `recommendations`.

### `GET /health`
Checks service health and Redis connectivity.
- **Response**: `{"status": "healthy", "service": "penetration-test-manager-ai", "redis": "connected|disconnected"}`
