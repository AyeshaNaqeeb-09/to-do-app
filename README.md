# Todo App API

A simple FastAPI-based Todo application with Neon PostgreSQL database integration.

## Project Structure

```
todo-app/
├── main.py           # Main FastAPI application with endpoints
├── models.py         # Pydantic models for request/response validation
├── database.py       # Database connection and initialization
├── pyproject.toml    # Project dependencies and configuration
├── .env              # Environment variables (database connection)
└── README.md         # This file
```

## Prerequisites

- Python 3.9+
- UV package manager (install from https://astral.sh/uv/)

## Installation & Setup

### 1. Install UV Package Manager

If you don't have UV installed, download it from: https://astral.sh/uv/

### 2. Install Dependencies

```bash
uv sync
```

This will read `pyproject.toml` and install all required dependencies.

### 3. Database Setup

The application will automatically create the required table on startup. The table schema is:

```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    description TEXT,
    day VARCHAR(50)
);
```

### 4. Environment Configuration

The `.env` file contains the Neon database connection string. You can modify it if needed:

```
DATABASE_URL=postgresql://neondb_owner:npg_yUjW87pcOiHt@ep-bitter-meadow-an2oe3s1-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

## Running the Application

Using UV:
```bash
uv run python main.py
```

Or directly:
```bash
python main.py
```

The application will start on `http://localhost:8000`

## API Endpoints

### 1. Health Check
- **Method:** GET
- **URL:** `/`
- **Description:** Check if the API is running

### 2. Create Todo (POST)
- **Method:** POST
- **URL:** `/todos`
- **Request Body:**
```json
{
    "id": 1,
    "title": "Buy groceries",
    "description": "Get milk, eggs, and bread",
    "day": "Monday"
}
```
- **Response (201 Created):**
```json
{
    "id": 1,
    "title": "Buy groceries",
    "created_at": "2026-04-10T12:34:56.789Z",
    "description": "Get milk, eggs, and bread",
    "day": "Monday"
}
```

### 3. Get Todo by ID (GET)
- **Method:** GET
- **URL:** `/todos/{todo_id}`
- **Example:** `/todos/1`
- **Response (200 OK):**
```json
{
    "id": 1,
    "title": "Buy groceries",
    "created_at": "2026-04-10T12:34:56.789Z",
    "description": "Get milk, eggs, and bread",
    "day": "Monday"
}
```

### 4. Get All Todos (GET)
- **Method:** GET
- **URL:** `/todos`
- **Response (200 OK):**
```json
[
    {
        "id": 1,
        "title": "Buy groceries",
        "created_at": "2026-04-10T12:34:56.789Z",
        "description": "Get milk, eggs, and bread",
        "day": "Monday"
    },
    {
        "id": 2,
        "title": "Complete project",
        "created_at": "2026-04-10T13:45:00.000Z",
        "description": "Finish the FastAPI integration",
        "day": "Tuesday"
    }
]
```

## API Documentation

Once the application is running, you can access the interactive API documentation:

- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## Error Handling

The API returns appropriate HTTP status codes:

- `200 OK` - Successful GET requests
- `201 Created` - Successful POST requests (via response_model)
- `400 Bad Request` - Invalid request or duplicate ID
- `404 Not Found` - Resource not found
- `500 Internal Server Error` - Server-side errors

## Testing the API

You can test the API using curl:

```bash
# Create a todo
curl -X POST "http://localhost:8000/todos" \
  -H "Content-Type: application/json" \
  -d '{
    "id": 1,
    "title": "Learn FastAPI",
    "description": "Master FastAPI basics",
    "day": "Wednesday"
  }'

# Get all todos
curl "http://localhost:8000/todos"

# Get a specific todo
curl "http://localhost:8000/todos/1"
```

## Technologies Used

- **FastAPI** - Modern Python web framework
- **Psycopg2** - PostgreSQL adapter for Python
- **Pydantic** - Data validation with Python type annotations
- **Uvicorn** - ASGI web server
- **Neon** - Serverless PostgreSQL database
- **UV** - Fast Python package manager

## Notes

- The `id` field is not auto-incremented. You must provide a unique ID when creating a todo.
- The `created_at` field is automatically set to the current timestamp when a todo is created.
- All timestamps are in UTC.
- CORS is enabled for all origins to allow cross-origin requests.

## Troubleshooting

If you encounter database connection issues:

1. Verify the DATABASE_URL in the `.env` file
2. Check your internet connection to Neon
3. Ensure SSL mode is enabled (it's required by Neon)
4. Check firewall settings on your machine

## License

This project is open source and available under the MIT License.
