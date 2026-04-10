# Todo App - Quick Start Guide

## What's Been Created

This is a complete Todo App with FastAPI backend and Neon PostgreSQL database. Here's what you have:

### Files:
- `main.py` - FastAPI application with all endpoints
- `models.py` - Pydantic models for data validation
- `database.py` - Database connection and initialization
- `pyproject.toml` - Project configuration for UV
- `requirements.txt` - Dependencies (alternative to UV)
- `.env` - Environment variables with database connection
- `test_setup.py` - Script to verify setup
- `.gitignore` - Git ignore rules

## Quick Start (Windows)

### Step 1: Install UV (One-time setup)

You have two options:

**Option A: Using Windows Package Manager (Recommended)**
```powershell
# If you have Windows Package Manager installed
winget install astral-sh.uv
```

**Option B: Using pip**
```powershell
pip install uv
```

**Option C: Download from website**
Visit https://astral.sh/uv/ and download the installer

### Step 2: Verify Installation

```powershell
uv --version
```

You should see something like: `uv 0.1.x`

### Step 3: Install Dependencies

Navigate to the project folder in PowerShell:
```powershell
cd "c:\Users\A A K\Desktop\todo app"
uv sync
```

This will create a virtual environment and install all dependencies.

### Step 4: Test the Setup

```powershell
uv run python test_setup.py
```

You should see messages confirming database connection and table creation.

### Step 5: Run the Server

```powershell
uv run python main.py
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
```

### Step 6: Access the API

Open your browser and go to:
- **API Documentation:** http://localhost:8000/docs
- **Alternative Documentation:** http://localhost:8000/redoc
- **Health Check:** http://localhost:8000/

## Database Schema

```sql
CREATE TABLE todos (
    id INTEGER PRIMARY KEY,              -- You provide the ID
    title VARCHAR(255) NOT NULL,         -- Required field
    created_at TIMESTAMP,                -- Auto-generated on creation
    description TEXT,                    -- Optional description
    day VARCHAR(50)                      -- Optional day of the week
);
```

## API Endpoints Summary

### 1. Health Check
```
GET /
```

### 2. Create Todo
```
POST /todos
Body: {
    "id": 1,
    "title": "Your task",
    "description": "Details about task",
    "day": "Monday"
}
```

### 3. Get Todo by ID
```
GET /todos/{id}
Example: GET /todos/1
```

### 4. Get All Todos
```
GET /todos
```

## Example Requests (Using PowerShell)

### Create a Todo
```powershell
$body = @{
    id = 1
    title = "Learn FastAPI"
    description = "Master FastAPI with Python"
    day = "Monday"
} | ConvertTo-Json

Invoke-WebRequest -Uri "http://localhost:8000/todos" `
  -Method POST `
  -ContentType "application/json" `
  -Body $body
```

### Get All Todos
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/todos" -Method GET
```

### Get Specific Todo
```powershell
Invoke-WebRequest -Uri "http://localhost:8000/todos/1" -Method GET
```

## Troubleshooting

### Issue: "uv: command not found" or "uv is not recognized"
**Solution:** 
1. Restart PowerShell after installing UV
2. Check installation: `Get-Command uv`
3. If not found, uninstall and reinstall

### Issue: "Database connection failed"
**Solution:**
1. Check internet connection
2. Verify DATABASE_URL in `.env` file
3. Make sure you're using the correct Neon connection string
4. Check firewall settings

### Issue: "Port 8000 already in use"
**Solution:**
Use a different port:
```powershell
uv run python -c "from main import app; import uvicorn; uvicorn.run(app, port=8001)"
```

## Alternative: Using pip instead of UV

If you prefer pip over UV:

```powershell
# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run the app
python main.py
```

## Project Structure

```
todo-app/
├── main.py              # Main FastAPI app
├── models.py            # Data models (Pydantic)
├── database.py          # Database functions
├── pyproject.toml       # Project config (for UV)
├── requirements.txt     # Dependencies (for pip)
├── test_setup.py        # Setup verification script
├── .env                 # Environment variables
├── .gitignore           # Git ignore rules
├── README.md            # Full documentation
└── QUICKSTART.md        # This file
```

## Next Steps

1. **Start the server** with `uv run python main.py`
2. **Open API docs** at http://localhost:8000/docs
3. **Try creating todos** using the Swagger UI interface
4. **Integrate with frontend** (React, Vue, Angular, etc.)

## Database Connection String Reference

```
postgresql://neondb_owner:npg_yUjW87pcOiHt@ep-bitter-meadow-an2oe3s1-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require
```

This is a Neon PostgreSQL serverless database with SSL enabled.

## Need Help?

1. Check the main `README.md` for detailed documentation
2. View API docs: http://localhost:8000/docs (when server is running)
3. Run `test_setup.py` to diagnose connection issues
4. Check the database connection in `.env`

---

**Your Todo App is ready to use!** 🚀
