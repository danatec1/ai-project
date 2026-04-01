# AI API Server

A production-ready AI API server powered by Anthropic's Claude, built with Python and FastAPI.

## Features

- **Claude AI Integration**: Seamlessly interact with Claude via REST API
- **Streaming Support**: Real-time streaming responses for better UX
- **Authentication**: JWT-based authentication and API key support
- **Production Ready**: Includes Docker support, logging, and error handling
- **Interactive Docs**: Auto-generated OpenAPI documentation
- **CORS Enabled**: Ready for frontend integration

## Tech Stack

- **Framework**: FastAPI
- **AI**: Anthropic Claude API
- **Authentication**: JWT (python-jose, passlib)
- **Server**: Uvicorn (ASGI)
- **Language**: Python 3.9+

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/danatec1/ai-project.git
cd ai-project
```

### 2. Set Up Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### 3. Configure Environment Variables

```bash
# Copy the example environment file
cp .env.example .env

# Edit .env and add your Anthropic API key
# ANTHROPIC_API_KEY=your_api_key_here
```

### 4. Run the Server

```bash
# Development mode (with auto-reload)
uvicorn app.main:app --reload

# Production mode
python -m app.main
```

The API will be available at `http://localhost:8000`

## API Endpoints

### Health Check

```bash
GET /health
```

### Chat with Claude

```bash
POST /api/v1/chat/
Content-Type: application/json

{
  "message": "Hello, Claude!",
  "conversation_history": [],
  "system_prompt": "You are a helpful assistant",
  "temperature": 1.0
}
```

### Stream Chat Response

```bash
POST /api/v1/chat/stream
Content-Type: application/json

{
  "message": "Tell me a story",
  "conversation_history": []
}
```

## Interactive Documentation

Once the server is running, visit:

- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## Docker Support

### Build Docker Image

```bash
docker build -t ai-api-server .
```

### Run Docker Container

```bash
docker run -d \
  --name ai-api \
  -p 8000:8000 \
  --env-file .env \
  ai-api-server
```

## Project Structure

```
ai-project/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── api/
│   │   └── routes/
│   │       ├── __init__.py
│   │       └── chat.py      # Chat endpoints
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # Configuration management
│   │   └── security.py      # Authentication utilities
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py       # Pydantic models
│   └── services/
│       ├── __init__.py
│       └── claude.py        # Claude API client
├── requirements.txt
├── .env.example
├── .gitignore
├── Dockerfile
└── README.md
```

## Configuration

All configuration is managed through environment variables. See `.env.example` for available options:

- `ANTHROPIC_API_KEY`: Your Anthropic API key (required)
- `SECRET_KEY`: Secret key for JWT tokens
- `PORT`: Server port (default: 8000)
- `LOG_LEVEL`: Logging level (default: INFO)

## Authentication

The API supports two authentication methods:

1. **JWT Tokens**: For user-based authentication
2. **API Keys**: For service-to-service communication

To use authentication, include the Bearer token in the Authorization header:

```bash
Authorization: Bearer <your_token>
```

## Development

### Running Tests

```bash
# Install dev dependencies
pip install pytest pytest-asyncio httpx

# Run tests
pytest
```

### Code Formatting

```bash
# Install formatting tools
pip install black isort

# Format code
black .
isort .
```

## License

MIT License - feel free to use this project for your own purposes.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## Support

For issues or questions, please open an issue on GitHub.

---

Built with ❤️ using FastAPI and Claude AI
