# Backend Challenge

A FastAPI-based backend service.

## Quick Start

The easiest way to run the application is using Docker:

```bash
docker-compose up --build
```

The API will be available at `http://localhost:8000`

## Manual Setup (Alternative)

If you prefer to run without Docker:

1. Create and activate a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Unix/macOS
# or
.\venv\Scripts\activate  # On Windows
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Start PostgreSQL:
   - Make sure PostgreSQL is running
   - Create a database named `challenge_db`
   - Default connection: `postgresql://postgres:postgres@localhost/challenge_db`

4. Start the server:
```bash
uvicorn app.api:app --reload --host 0.0.0.0 --port 8000
```

## API Documentation

Once running, access:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Development

- Format code: `black .`
- Run tests: `pytest`

## Project Structure

```
.
├── app/
│   ├── __init__.py
│   ├── api.py         # FastAPI application and routes
│   └── db.py          # Database configuration
├── requirements.txt   # Python dependencies
├── Dockerfile        # Container configuration
└── docker-compose.yml # Docker services configuration
```
