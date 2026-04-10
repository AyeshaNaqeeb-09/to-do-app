import pg8000
import os
from dotenv import load_dotenv
from contextlib import contextmanager

load_dotenv()

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://neondb_owner:npg_yUjW87pcOiHt@ep-bitter-meadow-an2oe3s1-pooler.c-6.us-east-1.aws.neon.tech/neondb?sslmode=require&channel_binding=require"
)

def parse_connection_string(db_url):
    """Parse PostgreSQL connection string"""
    # Connection string format: postgresql://user:password@host:port/database?options
    url = db_url.replace("postgresql://", "")
    
    # Extract credentials
    credentials, rest = url.split("@", 1)
    user, password = credentials.split(":", 1)
    
    # Extract host and database
    hostport, database_and_options = rest.split("/", 1)
    
    if ":" in hostport:
        host, port = hostport.split(":", 1)
        port = int(port)
    else:
        host = hostport
        port = 5432
    
    database = database_and_options.split("?", 1)[0]
    
    return {
        "user": user,
        "password": password,
        "host": host,
        "port": port,
        "database": database,
        "ssl": True
    }

def get_connection():
    """Create a database connection using pg8000"""
    conn_params = parse_connection_string(DATABASE_URL)
    # Remove ssl from parameters as pg8000 handles it differently
    ssl_param = conn_params.pop("ssl", True)
    # pg8000 uses ssl_context for SSL connections, not a boolean ssl parameter
    if ssl_param:
        import ssl
        conn_params["ssl_context"] = ssl.create_default_context()
    return pg8000.connect(**conn_params)

@contextmanager
def get_db_cursor(commit=False):
    """Context manager for database cursor"""
    conn = get_connection()
    try:
        cursor = conn.cursor()
        yield cursor
        if commit:
            conn.commit()
    except Exception:
        conn.rollback()
        raise
    finally:
        cursor.close()
        conn.close()

def init_db():
    """Initialize the database with the todos table"""
    try:
        with get_db_cursor(commit=True) as cursor:
            cursor.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY,
                title VARCHAR(255) NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                description TEXT,
                day VARCHAR(50)
            )
            """)
        print("Database table initialized successfully!")
        
    except Exception as e:
        print(f"Error initializing database: {e}")
        raise
