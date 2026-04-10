from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import TodoCreate, TodoResponse
from database import init_db, get_db_cursor
from datetime import datetime

app = FastAPI(
    title="Todo App API",
    description="A simple todo application API",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    init_db()


@app.get("/", tags=["Health"])
async def root():
    """Health check endpoint"""
    return {
        "message": "Todo App API is running!",
        "version": "0.1.0"
    }


@app.post("/todos", response_model=TodoResponse, tags=["Todos"])
async def create_todo(todo: TodoCreate):
    """
    Create a new todo item
    
    Request body:
    - id: integer (primary key)
    - title: string (required)
    - description: string (optional)
    - day: string (optional)
    """
    try:
        with get_db_cursor(commit=True) as cursor:
            # Check if ID already exists
            cursor.execute("SELECT id FROM todos WHERE id = %s", (todo.id,))
            if cursor.fetchone():
                raise HTTPException(
                    status_code=400,
                    detail=f"Todo with id {todo.id} already exists"
                )
            
            # Insert the new todo
            insert_query = """
            INSERT INTO todos (id, title, description, day, created_at)
            VALUES (%s, %s, %s, %s, CURRENT_TIMESTAMP)
            RETURNING id, title, created_at, description, day
            """
            
            cursor.execute(
                insert_query,
                (todo.id, todo.title, todo.description, todo.day)
            )
            
            result = cursor.fetchone()
            return TodoResponse(
                id=result[0],
                title=result[1],
                created_at=result[2],
                description=result[3],
                day=result[4]
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error creating todo: {str(e)}"
        )


@app.get("/todos/{todo_id}", response_model=TodoResponse, tags=["Todos"])
async def get_todo(todo_id: int):
    """
    Get a specific todo by ID
    
    Parameters:
    - todo_id: The ID of the todo to retrieve
    """
    try:
        with get_db_cursor() as cursor:
            cursor.execute(
                "SELECT id, title, created_at, description, day FROM todos WHERE id = %s",
                (todo_id,)
            )
            
            result = cursor.fetchone()
            if not result:
                raise HTTPException(
                    status_code=404,
                    detail=f"Todo with id {todo_id} not found"
                )
            
            return TodoResponse(
                id=result[0],
                title=result[1],
                created_at=result[2],
                description=result[3],
                day=result[4]
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving todo: {str(e)}"
        )


@app.get("/todos", response_model=list[TodoResponse], tags=["Todos"])
async def get_all_todos():
    """
    Get all todos
    
    Returns:
    - A list of all todo items
    """
    try:
        with get_db_cursor() as cursor:
            cursor.execute(
                "SELECT id, title, created_at, description, day FROM todos ORDER BY created_at DESC"
            )
            
            results = cursor.fetchall()
            
            return [
                TodoResponse(
                    id=result[0],
                    title=result[1],
                    created_at=result[2],
                    description=result[3],
                    day=result[4]
                )
                for result in results
            ]
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error retrieving todos: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
