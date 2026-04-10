from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import TodoCreate, TodoResponse, TodoUpdate, DeleteResponse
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


@app.put("/todos/{todo_id}", response_model=TodoResponse, tags=["Todos"])
async def update_todo(todo_id: int, todo: TodoUpdate):
    """
    Update a todo item by ID
    
    Parameters:
    - todo_id: The ID of the todo to update
    
    Request body:
    - title: string (optional)
    - description: string (optional)
    - day: string (optional)
    """
    try:
        with get_db_cursor(commit=True) as cursor:
            # Check if todo exists
            cursor.execute("SELECT id FROM todos WHERE id = %s", (todo_id,))
            if not cursor.fetchone():
                raise HTTPException(
                    status_code=404,
                    detail=f"Todo with id {todo_id} not found"
                )
            
            # Build update query dynamically
            update_fields = []
            update_values = []
            
            if todo.title is not None:
                update_fields.append("title = %s")
                update_values.append(todo.title)
            
            if todo.description is not None:
                update_fields.append("description = %s")
                update_values.append(todo.description)
            
            if todo.day is not None:
                update_fields.append("day = %s")
                update_values.append(todo.day)
            
            if not update_fields:
                raise HTTPException(
                    status_code=400,
                    detail="No fields to update provided"
                )
            
            update_values.append(todo_id)
            
            update_query = f"""
            UPDATE todos 
            SET {', '.join(update_fields)}
            WHERE id = %s
            RETURNING id, title, created_at, description, day
            """
            
            cursor.execute(update_query, update_values)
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
            detail=f"Error updating todo: {str(e)}"
        )


@app.delete("/todos/{todo_id}", response_model=DeleteResponse, tags=["Todos"])
async def delete_todo(todo_id: int):
    """
    Delete a todo item by ID
    
    Parameters:
    - todo_id: The ID of the todo to delete
    """
    try:
        with get_db_cursor(commit=True) as cursor:
            # Check if todo exists
            cursor.execute("SELECT id FROM todos WHERE id = %s", (todo_id,))
            if not cursor.fetchone():
                raise HTTPException(
                    status_code=404,
                    detail=f"Todo with id {todo_id} not found"
                )
            
            # Delete the todo
            cursor.execute("DELETE FROM todos WHERE id = %s", (todo_id,))
            
            return DeleteResponse(
                message=f"Todo with id {todo_id} deleted successfully",
                deleted_count=1
            )
            
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting todo: {str(e)}"
        )


@app.delete("/todos", response_model=DeleteResponse, tags=["Todos"])
async def delete_all_todos():
    """
    Delete all todos
    
    Returns:
    - A message confirming deletion and count of deleted todos
    """
    try:
        with get_db_cursor(commit=True) as cursor:
            # Get count of todos to delete
            cursor.execute("SELECT COUNT(*) FROM todos")
            count = cursor.fetchone()[0]
            
            if count == 0:
                return DeleteResponse(
                    message="No todos to delete",
                    deleted_count=0
                )
            
            # Delete all todos
            cursor.execute("DELETE FROM todos")
            
            return DeleteResponse(
                message=f"All {count} todos deleted successfully",
                deleted_count=count
            )
            
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Error deleting todos: {str(e)}"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, access_log=True)
